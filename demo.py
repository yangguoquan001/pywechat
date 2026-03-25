import pywinauto
import pyautogui
import win32gui
import time
from pyweixin.Uielements import Edits, Lists, ListItems, Main_window
from pyweixin.WinSettings import SystemSettings
from pyweixin.WeChatTools import Navigator, Tools, WxWindowManage
SystemSettings = SystemSettings()
Edits = Edits()
_lists = Lists()
list_items = ListItems()
Main_window = Main_window()

wx = WxWindowManage()
hwnd = wx.find_wx_window()
desktop = pywinauto.Desktop(backend="uia")


main_window = desktop.window(handle=hwnd)
print(main_window.window_text())
# main_window = Navigator.open_seperate_dialog_window(
#             friend=friend, window_minimize=False, close_weixin=False
#         )
# print(main_window.window_text())

# current_window=main_window.child_window(**Edits.CurrentChatEdit)
# print(current_window.window_text())
# print(current_window.print_ctrl_ids())


# conversation_list[0].double_click_input()

# 发送微信消息
# print(current_window.window_text()) # 需要打开独立窗口才能获取到好友名称
# edit_area.click_input()
# SystemSettings.copy_text_to_clipboard("你好")
# pyautogui.hotkey('ctrl','v',_pause=False)

conversations = main_window.child_window(**Main_window.ConversationList)
for conversation in conversations:
    window_texts = conversation.window_text().split("\n")
    # 匹配上“[1条]”这个格式的数据，代表有未读消息
    # print(conversation.window_text())

# 打开某个好友的独立聊天窗口以获取聊天内容
# friend="文件传输助手"
# conversations = main_window.child_window(**Main_window.ConversationList)
# for conversation in conversations:
#     if conversation.window_text()[:6] == friend:
#         conversation.double_click_input()
#         handle = desktop.window(**{'class_name':'mmui::ChatSingleWindow','title':f'{friend}'}).handle
#         current_window = desktop.window(handle=handle)
#         print(current_window.window_text())
#         break
# chatList = current_window.child_window(**_lists.FriendChatList)
# print(chatList.children(control_type="ListItem")) # 需要打开独立窗口才能获取到聊天记录
# messages = chatList.children(control_type="ListItem")
# for message in messages:
#     print(message.element_info.class_name, message.element_info.name)
    # 保存图片的逻辑 important：一定要确保图片名称不重复，因为该逻辑目前还未处理
    # if message.element_info.class_name == "mmui::ChatBubbleReferItemView":
        # rect = message.rectangle()
        # # rect 是一个对象，包含 left, top, right, bottom
        
        # # 调试：看看这个消息条到底有多大
        # print(f"坐标: L:{rect.left}, T:{rect.top}, R:{rect.right}, B:{rect.bottom}")
        
        # # 假设图片通常在消息条左侧 100 像素的位置
        # # absolute=True 表示使用屏幕绝对坐标
        # target_x = rect.right - 100 
        # target_y = rect.top + (rect.height() // 2) # 高度居中
        # message.click_input(button='right', coords=(target_x, target_y), absolute=True)
    #     # print(current_window.print_control_identifiers())
    #     menu = menu = current_window.child_window(
    #         title="另存为...", 
    #         auto_id="XMenuItem", 
    #         control_type="MenuItem"
    #     )
    #     menu.wait('exists', timeout=3)
        
    #     menu.click_input()

    #     time.sleep(1) 
    #     # print(current_window.print_control_identifiers())
    #     # 查找标题为“另存为”的窗口（注意：这个窗口通常没有 auto_id，因为它由系统生成）
    #     file_dialog = current_window.child_window(title="另存为...", control_type="Window")
        
    #     if file_dialog.exists(timeout=5):
    #         # 5. 输入保存路径
    #         # 找到文件名输入框（通常 ControlType 是 Edit）
    #         file_name_edit = file_dialog.child_window(title="文件名:", auto_id="FileNameControlHost", control_type="ComboBox")
            
    #         save_path = r"D:\MebRepos\pywechat\test.png" # 记得换成你的路径
    #         file_name_edit.click_input()
    #         file_name_edit.type_keys(save_path)
            
    #         # 6. 点击“保存”按钮
    #         save_button = file_dialog.child_window(title="保存(S)", auto_id="1", control_type="Button")
    #         save_button.click()
    #         print(f"图片保存成功：{save_path}")
    #     else:
    #         print("未发现保存对话框，可能点击未触发或延迟过高")

    # 语音转文字的逻辑
    # if message.element_info.class_name == "mmui::ChatVoiceItemView":
    #     before_len = len(message.element_info.name)
    #     rect = message.rectangle()
    #     # rect 是一个对象，包含 left, top, right, bottom
        
    #     # 调试：看看这个消息条到底有多大
    #     print(f"坐标: L:{rect.left}, T:{rect.top}, R:{rect.right}, B:{rect.bottom}")
        
    #     # 假设图片通常在消息条左侧 100 像素的位置
    #     # absolute=True 表示使用屏幕绝对坐标
    #     target_x = rect.right - 100 
    #     target_y = rect.top + (rect.height() // 2) # 高度居中
    #     message.click_input(button='right', coords=(target_x, target_y), absolute=True)
    #     menu= current_window.child_window(
    #         title="语音转文字", 
    #         auto_id="XMenuItem", 
    #         control_type="MenuItem"
    #     )
    #     menu.wait('exists', timeout=3)
        
    #     menu.click_input()
    #     print(message.element_info.name[before_len:])

    # print(message.element_info.class_name, message.element_info.name)
