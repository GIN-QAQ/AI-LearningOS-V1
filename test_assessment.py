from agents import LearningAgent
from database import db
from models import Subject

learning_agent = LearningAgent()

# 直接测试_start_assessment方法
print("测试_start_assessment方法...")

# 创建一个简单的会话对象（只包含必要字段）
class MockSession:
    def __init__(self):
        self.subject = Subject.CHINESE
        self.topic_id = None
        self.current_grade = "C"
        self.consecutive_failures = 0

mock_session = MockSession()

result = learning_agent._start_assessment(mock_session)
print(f"返回状态: {result['state']}")
print(f"是否是问题: {result['is_question']}")
if result['question']:
    print(f"生成的题目: {result['question'].content}")
    print(f"题目类型: {result['question'].question_type}")
else:
    print(f"没有生成题目，响应: {result['response']}")
