"""
Script لإرسال ترافك الشبكة إلى API
يستخدم البيانات المُنشأة من notebook
"""
import sys
import os
import json
import requests
from pathlib import Path
from typing import List, Dict, Any

# إضافة المسار الرئيسي
project_root = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
if project_root not in sys.path:
    sys.path.insert(0, project_root)

API_URL = "http://localhost:8000/api/v1"


def send_traffic_to_api(traffic_network: List[Dict[str, Any]], batch_size: int = 100):
    """
    إرسال ترافك الشبكة إلى API بشكل دفعات
    
    Args:
        traffic_network: قائمة بيانات ترافك الشبكة
                        كل عنصر يجب أن يحتوي على:
                        - metadata: Dict
                        - features: List[float]
        batch_size: حجم الدفعة الواحدة
    """
    print(f"📤 إرسال {len(traffic_network)} عينة ترافك إلى API...")
    print(f"🌐 API URL: {API_URL}/network-traffic")
    
    total_attacks = 0
    total_processed = 0
    
    # تقسيم البيانات إلى دفعات
    for i in range(0, len(traffic_network), batch_size):
        batch = traffic_network[i:i + batch_size]
        batch_num = (i // batch_size) + 1
        total_batches = (len(traffic_network) + batch_size - 1) // batch_size
        
        print(f"\n📦 معالجة الدفعة {batch_num}/{total_batches} ({len(batch)} عينة)...")
        
        try:
            # إرسال الدفعة
            response = requests.post(
                f"{API_URL}/network-traffic",
                json={"traffic": batch},
                headers={"Content-Type": "application/json"},
                timeout=60
            )
            
            if response.status_code == 200:
                result = response.json()
                attacks_in_batch = result['attacks_detected']
                total_attacks += attacks_in_batch
                total_processed += result['total_samples']
                
                print(f"   ✅ تم معالجة {result['total_samples']} عينة")
                print(f"   🚨 تم اكتشاف {attacks_in_batch} هجوم")
                print(f"   ⏱️  وقت المعالجة: {result['processing_time']:.3f}s")
                
                if attacks_in_batch > 0:
                    print(f"   📋 الهجمات المكتشفة:")
                    for attack in result['attacks'][:5]:  # عرض أول 5 هجمات
                        print(f"      - {attack['attack_type'].upper()}: "
                              f"{attack['confidence']:.2%} confidence "
                              f"(Source: {attack.get('source_ip', 'N/A')})")
                
            else:
                print(f"   ❌ فشل الإرسال: {response.status_code}")
                print(f"   Error: {response.text}")
                
        except requests.exceptions.ConnectionError:
            print(f"   ❌ فشل الاتصال بالـ API. تأكد من تشغيل الـ API أولاً!")
            print(f"   💡 قم بتشغيل: python api/main.py")
            return False
        except Exception as e:
            print(f"   ❌ خطأ: {e}")
            continue
    
    # ملخص النتائج
    print("\n" + "=" * 60)
    print("📊 ملخص النتائج")
    print("=" * 60)
    print(f"   ✅ إجمالي العينات المعالجة: {total_processed}")
    print(f"   🚨 إجمالي الهجمات المكتشفة: {total_attacks}")
    print(f"   📈 معدل الكشف: {(total_attacks/total_processed*100) if total_processed > 0 else 0:.2f}%")
    print("=" * 60)
    
    return True


def prepare_traffic_data(traffic_network: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
    """
    تحضير بيانات الترافك للتأكد من الصيغة الصحيحة
    
    Args:
        traffic_network: قائمة بيانات ترافك الشبكة من notebook
        
    Returns:
        قائمة بيانات جاهزة للإرسال
    """
    prepared = []
    
    for item in traffic_network:
        # التحقق من وجود البيانات المطلوبة
        if 'features' not in item and 'metadata' not in item:
            # إذا كانت البيانات في صيغة مختلفة
            if isinstance(item, dict):
                # محاولة استخراج البيانات
                metadata = item.get('metadata', {})
                features = item.get('features', [])
                
                if not features:
                    print(f"⚠️  تخطي عنصر: لا توجد features")
                    continue
                
                prepared.append({
                    'metadata': metadata,
                    'features': features if isinstance(features, list) else features.tolist()
                })
        else:
            # البيانات بالفعل بصيغة صحيحة
            prepared.append(item)
    
    return prepared


# مثال للاستخدام من notebook
if __name__ == "__main__":
    # هذا مثال - يجب استدعاءه من notebook
    print("""
    📝 مثال للاستخدام:
    
    من notebook، قم بتنفيذ:
    
    ```python
    # بعد إنشاء traffic_network
    exec(open('notebooks/send_traffic_to_api.py').read())
    
    # تحضير البيانات
    prepared_traffic = prepare_traffic_data(traffic_network)
    
    # إرسال البيانات
    send_traffic_to_api(prepared_traffic, batch_size=50)
    ```
    """)

