import re
from functools import lru_cache

# Fixed, versioned codebook: no hidden translation or approximate token counts.
CODEBOOK = {'yapay zekâ':'~A','Türkiye':'~B','Türkçe':'~C','merhaba':'~D','teşekkür ederim':'~E','bugün':'~F','yarın':'~G','lütfen':'~H','nasılsın':'~I','istiyorum':'~J','çünkü':'~K','olacak':'~L','hakkında':'~M','yardımcı':'~N','öğrenciler':'~O','araştırma':'~P','geliştirmek':'~Q','uygulama':'~R'}
# Encoded payload escapes all literal tildes to preserve exact round trips.
@lru_cache(maxsize=4)
def encoder(name):
    import tiktoken
    if name not in ('cl100k_base','o200k_base'):
        raise ValueError('Unsupported tokenizer')
    return tiktoken.get_encoding(name)

def compress(text):
    result=text.replace('~','~~')
    for word,code in sorted(CODEBOOK.items(),key=lambda kv:len(kv[0]),reverse=True):
        result=result.replace(word,code)
    return result

def decompress(text):
    # Single-pass decoder avoids recursively decoding replacement strings.
    inverse={v[1]:k for k,v in CODEBOOK.items()}
    out=[];i=0
    while i<len(text):
        if text[i]=='~' and i+1<len(text):
            next_char=text[i+1]
            if next_char=='~':out.append('~');i+=2;continue
            if next_char in inverse:out.append(inverse[next_char]);i+=2;continue
        out.append(text[i]);i+=1
    return ''.join(out)

def analyze(text,name='o200k_base'):
    enc=encoder(name)
    packed=compress(text)
    if decompress(packed)!=text:raise AssertionError('Round-trip failed')
    original=len(enc.encode(text));compressed=len(enc.encode(packed))
    # Dictionary is pre-shared; count it when not already available at receiver.
    dictionary_text='\n'.join(f'{v}={k}' for k,v in CODEBOOK.items())
    dictionary_tokens=len(enc.encode(dictionary_text))
    return {'original':original,'encoded':compressed,'saving':original-compressed,
            'saving_percent':round((original-compressed)*100/original,2) if original else 0,
            'with_dictionary':compressed+dictionary_tokens,'dictionary_tokens':dictionary_tokens,
            'compressed_text':packed,'roundtrip':True,'tokenizer':name}
