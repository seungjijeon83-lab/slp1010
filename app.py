import streamlit as st
import pandas as pd
from kiwipiepy import Kiwi

# 페이지 설정
st.set_page_config(page_title="아동 어휘 분석기", page_icon="🍎")

@st.cache_resource
def get_kiwi():
    return Kiwi()

def main():
    st.title("🍎 아동 어휘 수준 분석기")
    st.write("단어를 입력하면 품사를 분석하고 적절한 연습 문장을 추천합니다.")

    kiwi = get_kiwi()
    word = st.text_input("분석할 단어를 입력하세요:", placeholder="예: 학교, 달리다, 예쁘다")

    if word:
        # 형태소 분석
        analysis = kiwi.analyze(word)
        if not analysis:
            st.error("단어를 분석할 수 없습니다. 다시 입력해주세요.")
            return
            
        tokens = analysis[0][0]
        pos_list = [(t.form, t.tag) for t in tokens]

        st.subheader("📊 분석 결과")
        
        # 간단한 수준 판별 로직 (예시)
        main_tag = tokens[0].tag
        level = "초등 저학년"
        if len(word) > 3 or main_tag in ['NNG', 'NNP']:
            level = "초등 중/고학년"
            
        st.success(f"'**{word}**'는 **{level}** 수준에서 학습하기 좋은 단어입니다.")

        # 상세 정보 표
        df = pd.DataFrame(pos_list, columns=['단어', '품사'])
        st.table(df)

        st.subheader("📝 맞춤형 연습 문장")
        # 품사에 따른 문장 생성 로직 예시
        if 'NN' in main_tag: # 명사류
            st.info(f"1. 우리 동네에는 큰 **{word}**가 있어요.")
            st.info(f"2. 나는 오늘 **{word}**에 대해서 책을 읽었어요.")
        elif 'V' in main_tag: # 동사/형용사류
            st.info(f"1. 친구와 함께 즐겁게 **{word}** 활동을 해요.")
            st.info(f"2. 어떻게 하면 더 잘 **{word}** 수 있을까요?")
        else:
            st.info(f"1. **{word}**라는 단어를 넣어서 짧은 글을 지어보세요.")
            st.info(f"2. 이 단어는 어떤 뜻을 가지고 있나요?")

if __name__ == '__main__':
    main()
