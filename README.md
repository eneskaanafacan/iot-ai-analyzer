# 🛰️ IoT Veri Analisti AI: Yerel LLM Destekli Akıllı Analiz Portalı

Bu proje, **merak ile** geliştirilmiş deneysel bir **demo (PoC - Proof of Concept)** çalışmasıdır. Temel amacı, hassas IoT (Nesnelerin İnterneti) verilerinin internete çıkmadan, tamamen yerel bir altyapıda yapay zeka teknikleriyle (LLM & AI Agents) nasıl analiz edilebileceğini deneyimlemektir.

## 🌟 Proje Vizyonu ve Kullanım Amaçları

Günümüzde IoT cihazlarından akan veriler (sıcaklık, nem, voltaj vb.) genellikle bulut servislerine gönderilir. Ancak veri gizliliği ve güvenlik protokolleri gereği bu verilerin dış dünyaya çıkması her zaman istenmez. Bu uygulamanın sunduğu çözüm yaklaşımı şu alanlarda kullanılabilir:
* **Akıllı Tarım:** Sera sensör verilerini anlık analiz ederek sulama, mantar riski veya havalandırma önerileri sunar.
* **Endüstriyel İzleme:** Fabrikalardaki makine verilerini tarayarak anormallikleri (aşırı ısınma, basınç kaybı vb.) tespit eder.
* **Gizlilik Odaklı Analiz:** Verinin %100 yerelde kalması gereken askeri, medikal veya ticari gizli projeler için güvenilir bir altyapı sunar.

## 🛠️ Teknoloji Yığını ve Araçlar (Tech Stack)

Proje, modern yapay zeka ekosistemindeki güçlü açık kaynak araçların birleşimidir:

* **LLM (Large Language Model):** Qwen 2.5 (3B Parameters). Alibaba Cloud tarafından geliştirilen bu model, düşük parametre sayısına rağmen matematiksel muhakeme ve kod yazma yetenekleriyle (3B segmentinde) kendi sınıfının lideridir.
* **Orkestrasyon (AI Agent):** LangChain (Pandas Dataframe Agent). Kullanıcının doğal dilde sorduğu soruları arka planda gerçek Python koduna çevirir, veri setinde çalıştırır ve matematiksel olarak kesin sonuçlar üretir.
* **Çalışma Ortamı (Runtime):** Ollama. Büyük dil modellerinin (LLM) yerel bilgisayarda yüksek performansla ve API benzeri bir yapıyla çalışmasını sağlar.
* **Backend:** Flask (Python).
* **Frontend:** Tailwind CSS (Modern, karanlık tema odaklı ve Responsive UI).

### 🤖 Geliştirme Asistanları (AI Pair Programming)
Bu projenin kodlanması, hata ayıklanması (debugging), prompt mühendisliği ve mimari tasarım süreçlerinde dürüst bir "AI Pair Programming" (Yapay Zeka ile Eşli Programlama) yaklaşımı benimsenmiştir. Süreç boyunca **Google Gemini** ve **Antigravity** (AI kod asistanı) araçlarından aktif olarak destek alınmıştır. Yapay zeka entegrasyonu barındıran bir projeyi, yapay zeka asistanlarıyla omuz omuza geliştirmek bu çalışmanın en vizyoner taraflarından biridir.

## 🧠 Modelin Hikayesi: Donanım Sınırlarını GGUF ile Aşmak

Hugging Face gibi platformlarda bulunan orijinal açık kaynaklı yapay zeka modelleri, normal şartlarda çalışmak için devasa ekran kartlarına (16 GB, 24 GB veya daha fazla VRAM) ihtiyaç duyar. Benim geliştirme ortamımda ise **sadece 4GB VRAM** bulunuyordu.

Bu donanım engelini aşmak ve devasa bir yapay zekayı sıradan bir bilgisayara sığdırmak için **GGUF (GPT-Generated Unified Format)** teknolojisi ve **4-bit Quantization (Sıkıştırma)** yöntemleri kullanıldı:
* **Quantization (4-Bit Sıkıştırma):** Modelin beynindeki devasa ağırlıkları (ondalıklı matematiksel sayıları) kaliteden çok az ödün vererek daha küçük veri tiplerine (4-bit) sıkıştırdık. Bu sayede modelin hafızada (RAM/VRAM) kapladığı alan radikal biçimde küçüldü.
* **GGUF Formatı:** Sıkıştırılmış bu modeli, Ollama gibi yerel araçların ve standart işlemcilerin (CPU/GPU ortaklığıyla) çok hızlı okuyabileceği, tek parça ve optimize edilmiş bir dosya formatı olan GGUF'a çevirdik.

**Sonuç:** Buluttaki devasa sunucuların yapabileceği karmaşık veri analizlerini ve mantıksal çıkarımları, evdeki standart bir bilgisayarda, üstelik internet bağlantısı dahi olmadan çalıştırabilir hale getirdik.

## 🔐 Neden Yerel (Local) Çalışma?
Veri güvenliği bu projenin en temel çıkış noktasıdır.
1.  **Sıfır Veri Sızıntısı:** Uygulamaya yüklenen hiçbir sensör verisi OpenAI, Google veya herhangi bir bulut API'sine gönderilmez.
2.  **Çevrimdışı Çalışma (Offline):** İnternet bağlantısı tamamen kopsa dahi sistem analiz yapmaya ve sonuç üretmeye devam eder.
3.  **Hız ve Bağımsızlık:** Veri transferi dış bir ağ üzerinden yapılmadığı için gecikme (latency) donanımın elverdiği ölçüde minimuma iner ve dış servislerin çökmesinden etkilenmez.

---

## 🚀 Kurulum ve Kullanım Kılavuzu

### 1. Ön Hazırlık
Bilgisayarınızda yerel modelleri çalıştırmak için [Ollama](https://ollama.com/)'nın kurulu olması gerekmektedir. Ollama'yı kurduktan sonra terminalden projenin kalbi olan modeli indirin:
```bash
ollama pull qwen2.5:3b

```

### 2. Projeyi Klonlayın ve Bağımlılıkları Kurun

Python yüklü olduğundan emin olduktan sonra projeyi bilgisayarınıza çekin:

```bash
git clone [https://github.com/kullaniciadi/iot-ai-analyzer.git](https://github.com/kullaniciadi/iot-ai-analyzer.git)
cd iot-ai-analyzer
pip install -r requirements.txt

```

### 3. Uygulamayı Başlatın

Terminalde projenin dizinindeyken Flask sunucusunu ayağa kaldırın:

```bash
python app.py

```

Tarayıcınızı açın ve `http://localhost:5000` adresine gidin. Karşınıza modern analiz arayüzü çıkacaktır.

---

## 📊 Analiz Örnekleri (Kullanım Senaryosu)

Sistem, yüklediğiniz `.csv` dosyalarını bir veri bilimcisi gibi analiz eder. Repoda bulunan örnek `iot_verileri.csv` dosyasını arayüzden yüklediğinizde, aşağıdaki gibi doğal dilde sorular sorabilirsiniz:

**Soru 1:** "Veri setinde toplam kaç satır var ve kaç farklı Node ID bulunuyor?"

> **Yapay Zeka Yanıtı:** Veri setinizde toplam 192 satır kayıt bulunmaktadır. Bu kayıtlarda 25830, 25831 ve 25832 olmak üzere toplam 3 farklı benzersiz Node ID mevcuttur.

**Soru 2:** "Sıcaklığın 40 derecenin üzerine çıktığı durumlarda ortalama nem oranı nedir?"

> **Yapay Zeka Yanıtı:** Sıcaklığın 40°C eşiğini geçtiği durumlardaki kayıtlar incelendiğinde, bu anlardaki ortalama nem oranının %59.84 olduğu hesaplanmıştır.

**Soru 3:** "En yüksek sıcaklık hangi Node ID'de, ne zaman görüldü ve o anki toprak sıcaklığı neydi?"

> **Yapay Zeka Yanıtı:** En yüksek sıcaklık değeri olan 43.98°C, 25832 numaralı Node ID'de, 2026-04-03 15:12:00 tarihinde kaydedilmiştir. O andaki toprak sıcaklığı ise 41.38°C olarak ölçülmüştür.

*(Not: Model bu cevapları uydurmaz, arka planda dinamik olarak Pandas DataFrame kodu yazıp çalıştırarak kesin matematiksel sonuçları size sunar.)*

---

## 📁 Proje Yapısı

* `app.py`: Ana Flask sunucusu, rotalar ve LangChain AI Ajan mantığının bulunduğu core dosya.
* `templates/index.html`: Tailwind CSS ile hazırlanan, modern ve responsive kullanıcı arayüzü.
* `.gitignore`: Gereksiz önbellek (cache) ve gizli dosyaların repoya girmesini engelleyen yapı.
* `iot_verileri.csv`: Sistemi test etmeniz için bırakılmış örnek sensör veri seti.

## 📝 Son Sözler

Bu çalışma tamamen **öğrenim** amaçlıdır. Ticari kullanım senaryolarında, analiz hızını artırmak için donanım optimizasyonu (daha güçlü GPU'lar) ve LangChain tarafında ileri seviye prompt engineering çalışmaları gerekebilir.

* **Geliştirici:** Enes Kaan Afacan
* **Geliştirme Donanımı:** 16GB RAM | 4GB VRAM (NVIDIA GPU) | Ubuntu
