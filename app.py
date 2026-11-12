import streamlit as st
from engine import analyze,compress,decompress
st.set_page_config(page_title='TOKEN LAB',page_icon='🧪',layout='centered')
st.title('🧪 TOKEN LAB')
st.caption('Türkçe metin için kayıpsız kodlama deneyi · Gerçek tiktoken ölçümü')
name=st.selectbox('Tokenizer',['o200k_base','cl100k_base'])
text=st.text_area('Türkçe metin',height=170,placeholder='Türkçe metninizi yazın...')
if st.button('Gerçek token ölçümünü yap',type='primary'):
    try:
        result=analyze(text,name)
        c1,c2,c3=st.columns(3)
        c1.metric('Orijinal token',result['original'])
        c2.metric('Kodlanmış token',result['encoded'])
        c3.metric('Fark',result['saving'])
        st.code(result['compressed_text'])
        st.success('Kayıpsız geri çözme doğrulandı.')
        st.info(f"Kod kitabı her istekte gönderilirse toplam {result['with_dictionary']} token (kod kitabı: {result['dictionary_tokens']}). Kod kitabı önceden paylaşılmışsa kodlanmış token sayısı geçerlidir.")
        if result['saving']<=0:st.warning('Bu metinde token tasarrufu yok. Bu sonuç da bilimsel deneyin parçasıdır.')
        st.download_button('Sonucu CSV indir', 'original,encoded,net_with_dictionary,tokenizer\n'+f"{result['original']},{result['encoded']},{result['with_dictionary']},{name}\n",'token_lab_sonuc.csv','text/csv')
    except Exception as exc:
        st.error(f'Gerçek tokenizer çalışmadı: {exc}. Tahmini sayı gösterilmiyor.')
st.divider()
st.caption('Bu prototip, modelin sıkıştırılmış metni kendiliğinden anlayacağını iddia etmez. Modelin çözümleme bilgisine erişmesi gerekir. İngilizceyle eşit token maliyeti garanti değildir.')
