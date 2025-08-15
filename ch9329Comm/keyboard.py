import serial


class DataComm:
    """
    此类初始化两个字典，control_button_hex_dict和normal_button_hex_dict，它们包含键盘上控制和普通按钮的十六进制值。
    如果你需要更多的按钮，请自行根据协议文档补充
    """

    def __init__(self):
        self.control_button_hex_dict = {"NULL": b'\x00',
                                        "R_WIN": b"\x80",
                                        "R_ALT": b"\x40",
                                        "R_SHIFT": b"\x20",
                                        "R_CTRL": b"\x10",
                                        "L_WIN": b"\x08",
                                        "L_ALT": b"\x04",
                                        "L_SHIFT": b"\x02",
                                        "L_CTRL": b"\x01",
                                        }
        self.normal_button_hex_dict = {
            # 空/释放键
            "NU": b'\x00',  # NULL, No key pressed
            # 字母区 (A-Z)
            "AA": b'\x04', "BB": b'\x05', "CC": b'\x06', "DD": b'\x07', "EE": b'\x08',
            "FF": b'\x09', "GG": b'\x0A', "HH": b'\x0B', "II": b'\x0C', "JJ": b'\x0D',
            "KK": b'\x0E', "LL": b'\x0F', "MM": b'\x10', "NN": b'\x11', "OO": b'\x12',
            "PP": b'\x13', "QQ": b'\x14', "RR": b'\x15', "SS": b'\x16', "TT": b'\x17',
            "UU": b'\x18', "VV": b'\x19', "WW": b'\x1A', "XX": b'\x1B', "YY": b'\x1C',
            "ZZ": b'\x1D',
            # 数字及符号区 (主键盘上方)
            "11": b'\x1e',  # 1 and !
            "22": b'\x1f',  # 2 and @
            "33": b'\x20',  # 3 and #
            "44": b'\x21',  # 4 and $
            "55": b'\x22',  # 5 and %
            "66": b'\x23',  # 6 and ^
            "77": b'\x24',  # 7 and &
            "88": b'\x25',  # 8 and *
            "99": b'\x26',  # 9 and (
            "00": b'\x27',  # 0 and )
            # 标点符号
            "DS": b'\x2d',  # - and _ (Dash)
            "EQ": b'\x2e',  # = and + (Equal)
            "LB": b'\x2f',  # [ and { (Left Bracket)
            "RB": b'\x30',  # ] and } (Right Bracket)
            "BK": b'\x31',  # \ and | (Backslash)
            "SC": b'\x33',  # ; and : (Semicolon)
            "QT": b'\x34',  # ' and " (Quote)
            "GA": b'\x35',  # ` and ~ (Grave Accent)
            "CM": b'\x36',  # , and < (Comma)
            "DT": b'\x37',  # . and > (Dot)
            "SL": b'\x38',  # / and ? (Slash)
            # 控制与系统键
            "EN": b'\x28',  # Enter (主回车键, Enter_L)
            "ES": b'\x29',  # Escape
            "BS": b'\x2a',  # Backspace
            "TB": b'\x2b',  # Tab
            "SP": b'\x2c',  # Space (空格)
            "CL": b'\x39',  # Caps Lock
            "PS": b'\x46',  # Print Screen
            "LK": b'\x47',  # Scroll Lock
            "PB": b'\x48',  # Pause/Break
            
            # 功能键 (F1-F12)
            "F1": b'\x3a', "F2": b'\x3b', "F3": b'\x3c', "F4": b'\x3d', "F5": b'\x3e',
            "F6": b'\x3f', "F7": b'\x40', "F8": b'\x41', "F9": b'\x42', "FA": b'\x43', # F10
            "FB": b'\x44', "FC": b'\x45', # F11, F12
            # 导航键
            "IN": b'\x49',  # Insert
            "HM": b'\x4a',  # Home
            "PU": b'\x4b',  # Page Up
            "DE": b'\x4c',  # Delete
            "ED": b'\x4d',  # End
            "PD": b'\x4e',  # Page Down
            # 方向键
            "RT": b'\x4f',  # Right Arrow
            "LT": b'\x50',  # Left Arrow
            "DN": b'\x51',  # Down Arrow
            "UP": b'\x52',  # Up Arrow
            # 数字小键盘 (Numpad)
            "NL": b'\x53',  # Num Lock
            "N/": b'\x54',  # Numpad /
            "N*": b'\x55',  # Numpad *
            "N-": b'\x56',  # Numpad -
            "N+": b'\x57',  # Numpad +
            "NE": b'\x58',  # Numpad Enter (您之前版本中的'EN')
            "N1": b'\x59', "N2": b'\x5a', "N3": b'\x5b', "N4": b'\x5c', "N5": b'\x5d',
            "N6": b'\x5e', "N7": b'\x5f', "N8": b'\x60', "N9": b'\x61', "N0": b'\x62',
            "N.": b'\x63',  # Numpad . (dot)
            "PU": b'\x81',  # Numpad . (dot)
            "SL": b'\x38',  # Numpad . (dot)
        }

    """
    发送数据到串口。
    
    参数:
        data (str): 要发送的按键信息。
        ctrl (str): 要发送的控制键。
        port (serial): 要发送数据的串口。
    
    返回:
        bool: 如果数据成功发送，则为True，否则为False。
    """

    def send_data(self, data, ctrl='', port=serial):
        # 将字符转写为数据包
        HEAD = b'\x57\xAB'  # 帧头
        ADDR = b'\x00'  # 地址
        CMD = b'\x02'  # 命令
        LEN = b'\x08'  # 数据长度
        DATA = b''  # 数据

        # 控制键
        if ctrl == '':
            DATA += b'\x00'
        elif isinstance(ctrl, int):
            DATA += bytes([ctrl])
        else:
            DATA += self.control_button_hex_dict[ctrl]

        # DATA固定码
        DATA += b'\x00'

        # 读入data
        for i in range(0, len(data), 2):
            DATA += self.normal_button_hex_dict[data[i:i + 2]]
        if len(DATA) < 8:
            DATA += b'\x00' * (8 - len(DATA))
        else:
            DATA = DATA[:8]

        # print(DATA)

        # 分离HEAD中的值，并计算和
        HEAD_hex_list = []
        for byte in HEAD:
            HEAD_hex_list.append(byte)
        HEAD_add_hex_list = sum(HEAD_hex_list)

        # 分离DATA中的值，并计算和
        DATA_hex_list = []
        for byte in DATA:
            DATA_hex_list.append(byte)
        DATA_add_hex_list = sum(DATA_hex_list)

        #
        try:
            SUM = sum([HEAD_add_hex_list, int.from_bytes(ADDR, byteorder='big'),
                       int.from_bytes(CMD, byteorder='big'), int.from_bytes(LEN, byteorder='big'),
                       DATA_add_hex_list]) % 256  # 校验和
        except OverflowError:
            print("int too big to convert")
            return False
        packet = HEAD + ADDR + CMD + LEN + DATA + bytes([SUM])  # 数据包
        port.ser.write(packet)  # 将命令代码写入串口
        return True  # 如果成功，则返回True，否则引发异常

    """
    释放按钮。
    
    参数:
        serial (object): 用于发送数据的串行对象。
    
    返回:
        None
    """

    def release(serial):
        serial.send_data('')
