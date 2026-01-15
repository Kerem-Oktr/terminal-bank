# Terminal Bank

Python ile yazılmış, basit, terminal tabanlı bir bankacılık uygulaması. Kullanıcıların hesap oluşturmasına, bakiyelerini yönetmesine olanak tanır ve verileri CSV dosyalarını kullanarak kalıcı olarak saklar.

## Özellikler

-   **Kullanıcı Kaydı**: Kullanıcı adı ve şifre ile yeni bir hesap oluşturun.
-   **Güvenli Giriş**: Bilgilerinizle hesabınıza giriş yapın.
-   **Bakiye Yönetimi**:
    -   **Para Yatır**: Hesabınıza para ekleyin.
    -   **Para Çek**: Hesabınızdan para çekin.
    -   **Bakiye Görüntüle**: Güncel bakiyenizi anında kontrol edin.
-   **Kalıcı Depolama**: Tüm kullanıcı verileri ve bakiyeler bir CSV dosyasında (`csv/veritabani.csv`) saklanır, böylece uygulama kapatılıp açıldığında veriler kaybolmaz.
-   **Oturum Yönetimi**: Tek bir giriş oturumunda birden fazla işlem (yatırma, çekme vb.) yapabilirsiniz.

## Kullanılan Teknolojiler

-   **Python 3**: Temel programlama dili.
-   **Pandas**: Verimli CSV veri okuma ve yazma işlemleri için kullanıldı.
-   **CSV modülü**: İlk veri işleme ve dosya yapısı için kullanıldı.

## Kurulum ve Kullanım

1.  **Depoyu Klonlayın** (varsa):
    ```bash
    git clone https://github.com/kerem/terminal-bank.git
    cd terminal-bank
    ```

2.  **Gerekli Kütüphaneleri Yükleyin**:
    Bu proje `pandas` kütüphanesini gerektirir.
    ```bash
    pip install pandas
    ```
    *Not: Eğer belirli bir python sürümü kullanıyorsanız (örneğin python3.14), pandas'ı o sürüm için yüklediğinizden emin olun (örn: `python3.14 -m pip install pandas`).*

3.  **Uygulamayı Çalıştırın**:
    ```bash
    python3 main.py
    ```
    *Veya belirli bir sürüm kullanıyorsanız:*
    ```bash
    python3.14 main.py
    ```

## Kullanım Kılavuzu

1.  **Uygulamayı Başlatın**: Yukarıdaki komutu çalıştırın.
2.  **Kayıt Ol**: Yeni bir kullanıcı oluşturmak için `2` seçeneğini seçin.
3.  **Giriş Yap**: `1` seçeneğini seçin ve bilgilerinizi girin.
4.  **Parayı Yönet**: İşlem menüsünden Para Yatır, Para Çek veya Bakiye Görüntüle seçeneklerini kullanın.
5.  **Çıkış**: İşlem menüsünden çıkış yapmak için `4`'ü, ana menüden uygulamayı kapatmak için `3`'ü seçin.
