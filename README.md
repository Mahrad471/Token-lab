# TOKEN LAB — gerçek tokenizer web prototipi

## Çalıştır
`pip install -r requirements.txt`
`streamlit run app.py`

## Web'e yayımla
GitHub deposuna bu dört dosyayı yükle. https://share.streamlit.io adresinde depoyu ve `app.py` dosyasını seçip Deploy'a bas. Yayımlanmış bir URL henüz yoktur.

## Bilimsel sınırlar
Kodlama geri çözülebilir. Kod kitabı önceden paylaşılıyorsa tekil metin token maliyeti düşebilir veya artabilir. Kod kitabı iletiliyorsa ek maliyet mutlaka hesaba katılmalıdır. Bu yöntem modelin tokenizer'ını değiştirmez; modele çözme talimatı vermeden sıkıştırılmış metni anlayacağı varsayılamaz. Sıkıştırma başarı garantisi yoktur. `tiktoken` kurulu değilse gerçek sayı gösterilmez.
