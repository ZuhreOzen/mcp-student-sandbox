# MCP Student Sandbox

Bu depo, yazılım mühendisliği öğrencileri için çeşitli kod örnekleri ve pratik senaryolar içeren bir sandbox projesidir. Farklı programlama problemleri, hatalar ve güvenlik konularını keşfetmek ve düzeltmek için tasarlanmıştır.

## Genel Amaç

Proje, Python programlama dilinde:
- Kod kalitesi iyileştirmesi (clean code, modülerlik)
- Hata ayıklama ve düzeltme
- Güvenlik zafiyetleri analizi ve düzeltme
- Matematiksel problemlerin kodlanması

gibi konuları öğrenmek için örnekler sunmaktadır.

## Nasıl Çalıştırılır

1. **Gereksinimler**: Python 3.6+ yüklü olmalı.
2. **Kurulum**: Depoyu klonlayın ve dizine gidin.
   ```bash
   git clone <repo-url>
   cd mcp-student-sandbox
   ```
3. **Çalıştırma**: Her dosya bağımsız çalıştırılabilir.
   ```bash
   python <dosya_adı>.py
   ```

## Dosyalar

### spaghetti_logic.py
Veri işleme fonksiyonu. Sayısal verilere %15 oranında artış uygular, sonuçları ekrana yazdırır ve log dosyasına kaydeder. Clean code prensiplerine göre modüler hale getirilmiştir.

### failing_calculator.py
Ortalama hesaplama fonksiyonu. 100/x değerlerinin ortalamasını alır, ancak sıfır bölme hatası düzeltilmiştir. Sıfır değerleri atlanır ve validasyon eklenmiştir.

### secret_leak.py
Güvenlik zafiyeti örneği. Hardcoded AWS Secret Key içerir (test amaçlı). Güvenlik denetimi için kullanılır; gerçek projelerde çevre değişkenleri kullanılmalıdır.

### mystery_module.py
İkinci dereceden denklem köklerini hesaplayan fonksiyon. ax² + bx + c = 0 denkleminin köklerini döndürür. Karmaşık kökler için None döner.

## Katkıda Bulunma

- Hatalar veya iyileştirmeler için GitHub Issues açın.
- Pull Request'ler memnuniyetle kabul edilir.

## Lisans

Bu proje eğitim amaçlıdır ve MIT Lisansı altında lisanslanmıştır.