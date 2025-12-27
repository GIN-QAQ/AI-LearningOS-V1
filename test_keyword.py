from agents import LearningAgent

# 测试_wants_practice方法
learning_agent = LearningAgent()

test_messages = ["开始练习", "练习", "做题", "测试", "出题", "考考我"]
for msg in test_messages:
    result = learning_agent._wants_practice(msg)
    print(f"消息: '{msg}' -> 识别结果: {result}")

# 测试_wants_hint方法
test_messages = ["给我提示", "提示", "hint", "给点提示", "来点提示"]
for msg in test_messages:
    result = learning_agent._wants_hint(msg)
    print(f"消息: '{msg}' -> 识别结果: {result}")
