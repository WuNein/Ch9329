import serial
import ch9329Comm
import time

serial.ser = serial.Serial('COM3', 115200)  # 开启串口

# 键盘输出helloworld
keyboard = ch9329Comm.keyboard.DataComm()

char_to_keyname_map = {
    'a': "AA", 'b': "BB", 'c': "CC", 'd': "DD", 'e': "EE",
    'f': "FF", 'g': "GG", 'h': "HH", 'i': "II", 'j': "JJ",
    'k': "KK", 'l': "LL", 'm': "MM", 'n': "NN", 'o': "OO",
    'p': "PP", 'q': "QQ", 'r': "RR", 's': "SS", 't': "TT",
    'u': "UU", 'v': "VV", 'w': "WW", 'x': "XX", 'y': "YY",
    'z': "ZZ",
    '1': "11", '2': "22", '3': "33", '4': "44", '5': "55",
    '6': "66", '7': "77", '8': "88", '9': "99", '0': "00",
    ' ': "SP", # 空格
    '-': "DM", # Dash/Minus
    '=': "EQ", # Equal
    '/': "SL", # Slash
    '.': "DT", # Dot
    ',': "CM", # Comma
    ';': "SC", # Semicolon
    "'": "QT", # Quote
    '[': "LB", # Left Bracket
    ']': "RB", # Right Bracket
    '\\': "BK", # Backslash
    '\n': "EN",
    '`': "GA", # Grave Accent
    # 大写字母和需要Shift的符号处理：
    # 这些都需要按下 Shift，所以它们不直接映射到双字母键名
    # 而是映射到其小写/无Shift形式的键名，并指示需要Shift
    'A': ("AA", True), 'B': ("BB", True), 'C': ("CC", True), 'D': ("DD", True), 'E': ("EE", True),
    'F': ("FF", True), 'G': ("GG", True), 'H': ("HH", True), 'I': ("II", True), 'J': ("JJ", True),
    'K': ("KK", True), 'L': ("LL", True), 'M': ("MM", True), 'N': ("NN", True), 'O': ("OO", True),
    'P': ("PP", True), 'Q': ("QQ", True), 'R': ("RR", True), 'S': ("SS", True), 'T': ("TT", True),
    'U': ("UU", True), 'V': ("VV", True), 'W': ("WW", True), 'X': ("XX", True), 'Y': ("YY", True),
    'Z': ("ZZ", True),
    '!': ("11", True), '@': ("22", True), '#': ("33", True), '$': ("44", True), '%': ("55", True),
    '^': ("66", True), '&': ("77", True), '*': ("88", True), '(': ("99", True), ')': ("00", True),
    '_': ("DM", True), '+': ("EQ", True), '?': ("SL", True), '>': ("DT", True), '<': ("CM", True),
    ':': ("SC", True), '"': ("QT", True), '{': ("LB", True), '}': ("RB", True), '|': ("BK", True),
    '~': ("GA", True),
    }

something = "Password\n"
for item in something:
    if isinstance(char_to_keyname_map[item], str):
        keyboard.send_data(char_to_keyname_map[item])
        keyboard.release() 
    elif isinstance(char_to_keyname_map[item], tuple):
        keyboard.send_data(char_to_keyname_map[item][0], 0x02)
        keyboard.release() 

import base64
text = "妙不可言"
text_bytes = text.encode('utf-8')  # 先转换为bytes
base64_bytes = base64.b64encode(text_bytes)  # base64编码
input_some = base64_bytes.decode() + " "

def send_grouped_keys(string, max_group_size=2):
    i = 0
    while i < len(string):
        current_item = string[i]
        current_type = type(char_to_keyname_map[current_item])
        
        # 收集相同类型的连续字符
        group = []
        while (i < len(string) and 
               len(group) < max_group_size and 
               type(char_to_keyname_map[string[i]]) == current_type):
            
            # i -1 == i 的需要重新分组
            # 这个逻辑没有实现
            if i >= 1 and string[i] == string[i-1] and len(group) > 0:
                break
            group.append(string[i])
            i += 1
        
        # 根据类型发送这一组
        if current_type == str:
            # 将映射后的键名拼接起来发送
            combined_keys = ''.join(char_to_keyname_map[char] for char in group)
            keyboard.send_data(combined_keys)
            keyboard.release()
        elif current_type == tuple:
            # tuple类型逐个发送（因为每个都有修饰符）
            for char in group:
                keyboard.send_data(char_to_keyname_map[char][0], 0x02)
                keyboard.release()
        time.sleep(0.005)

send_grouped_keys(input_some)

# 在Ubuntu机器上设置快捷键：
# xclip -o -selection primary | tr -d '[:space:]' | base64 -d | xclip -selection clipboard


