import streamlit as st
import requests
import pandas as pd

API = "http://127.0.0.1:8000"

st.set_page_config(page_title='Buyer Screening Advanced', layout='wide')
st.title('Buyer Screening — Advanced Demo')

col1, col2 = st.columns([1,2])

with col1:
    st.header('Buyers')
    try:
        buyers = requests.get(API + '/buyers').json()
    except Exception as e:
        st.error('Cannot fetch buyers, start backend. ' + str(e))
        buyers = []
    buyer_map = {b['buyer_id']: b for b in buyers}
    sel = st.selectbox('Select Buyer', list(buyer_map.keys())) if buyers else None

    if sel:
        if st.button('Score buyer'):
            res = requests.get(API + f'/score/{sel}').json()
            st.session_state['last_score'] = res

        if st.button('Simulate high velocity (rescore)'):
            # Call backend to simulate suspicious activity
            requests.post(API + f'/rescore_simulate/{sel}')
            # Fetch updated score
            res = requests.get(API + f'/score/{sel}').json()
            st.session_state['last_score'] = res

with col2:
    st.header('Risk Report')
    if 'last_score' in st.session_state and st.session_state['last_score']:
        out = st.session_state['last_score']
        lvl = 'High' if out['probability_high_risk']>0.65 else 'Medium' if out['probability_high_risk']>0.45 else 'Low'
        if lvl=='High':
            st.error(f'🚨 {lvl}')
        elif lvl=='Medium':
            st.warning(f'⚠️ {lvl}')
        else:
            st.success(f'✅ {lvl}')

        st.write('**Probability (model):**', out.get('probability_high_risk'))
        st.write('**Reason codes (rules):**', out.get('reason_codes', []))
        st.subheader('Feature contributions (SHAP approx)')
        shap_vals = out.get('shap', [])
        if shap_vals:
            df = pd.DataFrame(shap_vals).sort_values('shap_value', key=abs, ascending=False)
            st.table(df)
        st.subheader('Raw features used for model')
        st.json(out.get('features', {}))
    else:
        st.info('Select a buyer and press Score buyer to see details.')

