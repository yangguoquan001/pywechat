from fastmcp import FastMCP
import sys
import os
import time
from concurrent.futures import ThreadPoolExecutor

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from pyweixin import Messages
from pyweixin.WeChatTools import Navigator as Nav, Tools
from pyweixin.WinSettings import SystemSettings
from pyweixin.Uielements import Edits, Lists

# Create instance of Lists class
_lists = Lists()

mcp = FastMCP("WeChat MCP Server")


@mcp.tool()
def send_message(friend: str, message: str) -> str:
    """
    发送消息给好友或群聊

    Args:
        friend: 好友或群聊的备注名称
        message: 要发送的消息内容

    Returns:
        发送结果
    """
    try:
        Messages.send_messages_to_friend(friend=friend, messages=[message])
        return f"消息已发送给: {friend}"
    except Exception as e:
        return f"发送消息失败: {str(e)}"


@mcp.tool()
def send_messages(friend: str, messages: list[str]) -> str:
    """
    发送多条消息给好友或群聊

    Args:
        friend: 好友或群聊的备注名称
        messages: 要发送的消息列表

    Returns:
        发送结果
    """
    try:
        Messages.send_messages_to_friend(friend=friend, messages=messages)
        return f"已发送{len(messages)}条消息给: {friend}"
    except Exception as e:
        return f"发送消息失败: {str(e)}"


@mcp.tool()
def send_message_to_group(
    group: str, message: str, at_members: list[str] = None, at_all: bool = False
) -> str:
    """
    发送消息到群聊，可以@群成员

    Args:
        group: 群聊的备注名称
        message: 要发送的消息内容
        at_members: 需要@的群成员昵称列表
        at_all: 是否@所有人

    Returns:
        发送结果
    """
    try:
        if at_members is None:
            at_members = []
        Messages.send_messages_to_friend(
            friend=group, messages=[message], at_members=at_members, at_all=at_all
        )
        return f"消息已发送到群聊: {group}"
    except Exception as e:
        return f"发送消息失败: {str(e)}"


def _listen_single_chat(args):
    """单线程监听单个好友/群聊的消息，只返回好友发送的消息"""
    friend, duration = args
    try:
        duration_seconds = Tools.match_duration(duration)
        if duration_seconds is None:
            return {friend: {"error": "监听时长格式错误，应为 '30s', '1min', '1h' 等"}}

        dialog_window = Nav.open_seperate_dialog_window(
            friend=friend, window_minimize=True, close_weixin=False
        )

        chatList = dialog_window.child_window(**_lists.FriendChatList)
        input_edit = dialog_window.child_window(**Edits.InputEdit)
        Tools.activate_chatList(chatList)

        friend_messages = []
        initial_runtime_id = 0
        if chatList.children(control_type="ListItem"):
            initial_message = chatList.children(control_type="ListItem")[-1]
            initial_runtime_id = initial_message.element_info.runtime_id

        end_timestamp = time.time() + duration_seconds
        SystemSettings.open_listening_mode(volume=False)

        while time.time() < end_timestamp:
            if chatList.children(control_type="ListItem"):
                newMessage = chatList.children(control_type="ListItem")[-1]
                runtime_id = newMessage.element_info.runtime_id
                if runtime_id != initial_runtime_id:
                    is_my_bubble = Tools.is_my_bubble(
                        dialog_window, newMessage, input_edit
                    )
                    if (
                        not is_my_bubble
                        and newMessage.class_name() == "mmui::ChatTextItemView"
                    ):
                        msg_text = newMessage.window_text()
                        friend_messages.append(msg_text)
                    initial_runtime_id = runtime_id

        SystemSettings.close_listening_mode()
        dialog_window.close()

        result_text = "\n".join(friend_messages) if friend_messages else ""
        return {friend: result_text}
    except Exception as e:
        return {friend: {"error": str(e)}}


@mcp.tool()
def listen_single_chat(friend: str, duration: str = "15s") -> dict:
    """
    监听单个好友或群聊的消息

    Args:
        friend: 好友或群聊的备注名称
        duration: 监听持续时间，格式如 "30s", "1min", "1h"

    Returns:
        监听结果，包含该好友/群聊的消息内容
    """
    try:
        result = _listen_single_chat((friend, duration))
        return result
    except Exception as e:
        return {friend: {"error": str(e)}}

@mcp.tool()
def listen_chat(friends: list[str], duration: str = "30s") -> dict:
    """
    监听指定好友或群聊的消息（支持多线程监听多个好友/群聊）

    Args:
        friends: 好友或群聊的备注名称列表
        duration: 监听持续时间，格式如 "30s", "1min", "1h"

    Returns:
        监听结果，包含各好友/群聊的消息内容
    """
    try:
        if not friends:
            return {"error": "好友列表不能为空"}

        if len(friends) == 1:
            result = _listen_single_chat((friends[0], duration))
            return result

        durations = [duration] * len(friends)
        args_list = list(zip(friends, durations))

        with ThreadPoolExecutor() as pool:
            results = pool.map(_listen_single_chat, args_list)

        combined_result = {}
        for r in results:
            combined_result.update(r)

        return combined_result
    except Exception as e:
        return {"error": str(e)}


if __name__ == "__main__":
    mcp.run(transport="stdio")
