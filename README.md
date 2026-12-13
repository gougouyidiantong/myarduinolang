```

\# myarduinolang 🤖

Arduino 中文脚本翻译器，依赖 Arduino IDE 2！



> pip安装包名字：\*\*myarduinolang\*\*

> Python导入模块名字：\*\*myarduinolang\*\*



\## 依赖

本地提前装好 Arduino IDE 2，用来编译和上传板子。



\## 支持关键字（1.0.0）

\- `引脚模式 引脚号,输出` / `引脚模式 引脚号,输入` → pinMode

\- `高电平 引脚号` → digitalWrite HIGH

\- `低电平 引脚号` → digitalWrite LOW

\- `等待 毫秒` → delay

\- `串口初始化 波特率` → Serial.begin

\- `串口输出 "内容"` → Serial.print

\- `循环开始`、`循环结束`：放到 loop 里面运行



\## 使用示例

```python

from myarduinolang import ArduinoTranslator



t = ArduinoTranslator()



code = """

引脚模式 13,输出

串口初始化 9600

循环开始

高电平 13

等待 500

串口输出 "灯亮啦"

低电平 13

等待 500

串口输出 "灯灭啦"

循环结束

"""



ino\_text = t.translate(code)

print(ino\_text)

\# 可以把 ino\_text 保存成 test.ino，再用 Arduino IDE 2 打开

```



\## 注意



\- 目前只有基础功能，后面再加别的功能

\- 翻译只生成代码，不自动烧录，烧录交给 Arduino IDE 2

