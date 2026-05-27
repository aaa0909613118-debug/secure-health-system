import streamlit as st
import sqlite3
import pandas as pd
import datetime
import matplotlib.pyplot as plt

from security import *
from database import *
# 初始化 DB
init_users()
init_health()
# Session
if "login" not in st.session_state:
    st.session_state.login = False

if "username" not in st.session_state:
    st.session_state.username = None

if "key" not in st.session_state:
    st.session_state.key = None
# Title
st.title("健康管理系統")
# Login
if not st.session_state.login:
    menu = st.sidebar.selectbox(
        "選擇功能",
        ["登入", "註冊"]
    )
    username = st.text_input("帳號")

    password = st.text_input(
        "密碼",
        type="password"
    )
    # 註冊
    if menu == "註冊":

        if st.button("建立帳號"):

            if username == "" or password == "":
                st.error("請輸入帳號密碼")

            else:

                conn = sqlite3.connect(USER_DB)
                cursor = conn.cursor()

                try:

                    hashed = hash_password(password)

                    cursor.execute("""
                    INSERT INTO users
                    VALUES (?, ?)
                    """, (
                        username,
                        hashed
                    ))

                    conn.commit()

                    st.success("註冊成功")

                except:
                    st.error("帳號已存在")

                conn.close()
    # 登入

    else:

        if st.button("登入"):

            conn = sqlite3.connect(USER_DB)
            cursor = conn.cursor()

            cursor.execute("""
            SELECT password
            FROM users
            WHERE username=?
            """, (username,))

            row = cursor.fetchone()

            conn.close()

            if row is None:

                st.error("帳號不存在")

            else:

                if verify_password(
                        password,
                        row[0]
                ):

                    st.session_state.login = True
                    st.session_state.username = username
                    st.session_state.key = generate_key(password)

                    st.rerun()

                else:

                    st.error("密碼錯誤")
# 主系統
else:
    st.success(
        f"歡迎 {st.session_state.username}"
    )

    if st.button("登出"):

        st.session_state.login = False
        st.session_state.username = None
        st.session_state.key = None
        st.rerun()
    st.divider()
    # 輸入健康資料
    st.header("輸入健康資料")

    systolic = st.number_input(
        "收縮壓",
        50,
        250
    )

    diastolic = st.number_input(
        "舒張壓",
        30,
        180
    )

    sugar = st.number_input(
        "血糖",
        20,
        600
    )

    weight = st.number_input(
        "體重(kg)",
        1.0,
        300.0
    )

    height = st.number_input(
        "身高(cm)",
        50.0,
        250.0
    )

    if st.button("儲存資料"):

        add_health_data(
            st.session_state.username,
            st.session_state.key,
            str(datetime.date.today()),
            systolic,
            diastolic,
            sugar,
            weight,
            height
        )

        st.success("資料已加密儲存")

    st.divider()
    # 查詢資料
    st.header("健康紀錄")

    rows = get_health_data(
        st.session_state.username,
        st.session_state.key
    )

    if rows:

        df = pd.DataFrame(rows)

        st.dataframe(df)
        # BMI
        st.header("BMI 趨勢")
        bmi_list = []
        for i in rows:

            w = float(i["體重"])
            h = float(i["身高"]) / 100

            bmi = w / (h ** 2)

            bmi_list.append(bmi)

        fig, ax = plt.subplots()

        ax.plot(
            range(len(bmi_list)),
            bmi_list,
            marker="o"
        )
        ax.set_ylabel("BMI")

        st.pyplot(fig)

    else:

        st.info("目前沒有資料")