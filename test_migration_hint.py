#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
测试迁移测试阶段的提示功能
"""

import requests
import json

# 后端API地址
BASE_URL = "http://127.0.0.1:8000"

def test_migration_hint():
    """测试迁移测试阶段的提示功能"""
    print("=== 测试迁移测试阶段的提示功能 ===")
    
    # 1. 创建新会话
    print("\n1. 创建新会话...")
    create_session_data = {
        "subject": "chinese",
        "student_id": "test_user_123"
    }
    
    try:
        response = requests.post(f"{BASE_URL}/api/sessions", json=create_session_data)
        response.raise_for_status()
        session_data = response.json()
        session_id = session_data["session_id"]
        print(f"✅ 会话创建成功，ID: {session_id}")
    except requests.exceptions.RequestException as e:
        print(f"❌ 创建会话失败: {e}")
        return False
    
    # 2. 直接进入迁移测试阶段（模拟学习完成后）
    print("\n2. 初始化迁移测试阶段...")
    
    # 先发送一条消息，让系统进入迁移测试状态
    test_message = {
        "session_id": session_id,
        "message": "我准备好了迁移测试",
        "student_id": "test_user_123"
    }
    
    try:
        # 可能需要多次调用才能进入迁移测试状态
        for i in range(3):
            response = requests.post(f"{BASE_URL}/api/chat", json=test_message)
            response.raise_for_status()
            chat_response = response.json()
            print(f"   第{i+1}次调用结果: {chat_response['response'][:50]}...")
            
            # 检查是否返回了题目
            if "is_question" in chat_response and chat_response["is_question"]:
                print("✅ 已进入评估/迁移测试状态")
                break
        
        # 3. 请求提示
        print("\n3. 请求提示...")
        hint_message = {
            "session_id": session_id,
            "message": "给我提示",
            "student_id": "test_user_123"
        }
        
        response = requests.post(f"{BASE_URL}/api/chat", json=hint_message)
        response.raise_for_status()
        hint_response = response.json()
        
        print(f"✅ 提示请求成功，状态码: {response.status_code}")
        print(f"   返回结果类型: {'问题' if hint_response['is_question'] else '普通回复'}")
        print(f"   返回状态: {hint_response['state']}")
        print(f"\n📝 提示内容:")
        print(hint_response['response'])
        
        # 检查是否包含提示格式
        if "【解题提示】" in hint_response['response'] and "提示1" in hint_response['response']:
            print("\n✅ 提示格式正确，包含了预期的提示结构")
            return True
        else:
            print("\n⚠️ 提示格式可能不符合预期")
            return False
            
    except requests.exceptions.RequestException as e:
        print(f"❌ API调用失败: {e}")
        if hasattr(e, 'response'):
            print(f"   错误响应: {e.response.text}")
        return False
    except Exception as e:
        print(f"❌ 测试过程中发生错误: {e}")
        import traceback
        traceback.print_exc()
        return False

if __name__ == "__main__":
    success = test_migration_hint()
    if success:
        print("\n🎉 所有测试通过！迁移测试阶段的提示功能正常工作。")
    else:
        print("\n❌ 测试失败！迁移测试阶段的提示功能可能存在问题。")
