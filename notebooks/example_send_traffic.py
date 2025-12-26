"""
مثال بسيط لإرسال ترافك الشبكة إلى API
يمكن استخدامه مباشرة في notebook
"""
import sys
import os
from pathlib import Path

# إضافة المسار الرئيسي
project_root = Path(__file__).parent.parent
sys.path.insert(0, str(project_root))

import requests

API_URL = "http://localhost:8000/api/v1"


def send_traffic_sample(traffic_network):
    """
    إرسال عينة من ترافك الشبكة إلى API
    
    Args:
        traffic_network: قائمة بيانات ترافك الشبكة
        
    Usage:
        send_traffic_sample(traffic_network[:100])  # أول 100 عينة
    """
    print(f"📤 إرسال {len(traffic_network)} عينة إلى API...")
    
    try:
        response = requests.post(
            f"{API_URL}/network-traffic",
            json={"traffic": traffic_network},
            headers={"Content-Type": "application/json"},
            timeout=60
        )
        
        if response.status_code == 200:
            result = response.json()
            print(f"✅ نجح الإرسال!")
            print(f"   - العينات المعالجة: {result['total_samples']}")
            print(f"   - الهجمات المكتشفة: {result['attacks_detected']}")
            print(f"   - معدل الكشف: {result['detection_rate']:.2f}%")
            print(f"   - وقت المعالجة: {result['processing_time']:.3f}s")
            
            if result['attacks_detected'] > 0:
                print(f"\n   🚨 تفاصيل الهجمات:")
                for attack in result['attacks'][:3]:  # أول 3 هجمات
                    print(f"      - {attack['attack_type'].upper()}: "
                          f"confidence={attack['confidence']:.2%}, "
                          f"IP={attack.get('source_ip', 'N/A')}")
            
            return result
        else:
            print(f"❌ فشل الإرسال: {response.status_code}")
            print(f"   Error: {response.text}")
            return None
            
    except requests.exceptions.ConnectionError:
        print("❌ فشل الاتصال بالـ API")
        print("   💡 تأكد من تشغيل API: python api/main.py")
        return None
    except Exception as e:
        print(f"❌ خطأ: {e}")
        return None


# مثال للاستخدام:
if __name__ == "__main__":
    print("""
    📝 مثال للاستخدام في notebook:
    
    # بعد إنشاء traffic_network في notebook
    from example_send_traffic import send_traffic_sample
    
    # إرسال أول 100 عينة
    result = send_traffic_sample(traffic_network[:100])
    
    # أو إرسال كل البيانات
    result = send_traffic_sample(traffic_network)
    """)

