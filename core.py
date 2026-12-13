class ArduinoTranslator:
    def __init__(self):
        self.setup_lines = []
        self.loop_lines = []
        self.in_loop = False

    def translate(self, text):
        lines = text.splitlines()
        for line in lines:
            line = line.strip()
            if not line:
                continue

            # 引脚模式
            if line.startswith("引脚模式 "):
                rest = line.removeprefix("引脚模式 ").strip()
                pin_str, mode_str = rest.split(",")
                pin = pin_str.strip()
                if mode_str.strip() == "输出":
                    m = "OUTPUT"
                elif mode_str.strip() == "输入":
                    m = "INPUT"
                else:
                    m = mode_str.strip()
                self.setup_lines.append(f"pinMode({pin}, {m});")
                continue

            # 串口初始化
            if line.startswith("串口初始化 "):
                baud = line.removeprefix("串口初始化 ").strip()
                self.setup_lines.append(f"Serial.begin({baud});")
                continue

            # 循环开始
            if line == "循环开始":
                self.in_loop = True
                continue
            # 循环结束
            if line == "循环结束":
                self.in_loop = False
                continue

            # 高电平
            if line.startswith("高电平 "):
                pin = line.removeprefix("高电平 ").strip()
                cmd = f"digitalWrite({pin}, HIGH);"
                if self.in_loop:
                    self.loop_lines.append(cmd)
                else:
                    self.setup_lines.append(cmd)
                continue
            # 低电平
            if line.startswith("低电平 "):
                pin = line.removeprefix("低电平 ").strip()
                cmd = f"digitalWrite({pin}, LOW);"
                if self.in_loop:
                    self.loop_lines.append(cmd)
                else:
                    self.setup_lines.append(cmd)
                continue

            # 等待
            if line.startswith("等待 "):
                ms = line.removeprefix("等待 ").strip()
                cmd = f"delay({ms});"
                if self.in_loop:
                    self.loop_lines.append(cmd)
                else:
                    self.setup_lines.append(cmd)
                continue

            # 串口输出
            if line.startswith("串口输出 "):
                content = line.removeprefix("串口输出 ").strip()
                cmd = f"Serial.print({content});"
                if self.in_loop:
                    self.loop_lines.append(cmd)
                else:
                    self.setup_lines.append(cmd)
                continue

        # 拼出完整ino
        ino = "void setup(){\n"
        for l in self.setup_lines:
            ino += "  " + l + "\n"
        ino += "}\n\nvoid loop(){\n"
        for l in self.loop_lines:
            ino += "  " + l + "\n"
        ino += "}\n"
        return ino
