import streamlit as st
import random

# -------------------------
# Command Dataset (expandable)
# -------------------------
commands = [
    {"q": "Capture on interface eth0", "a": "tshark -i eth0", "e": "Use -i for interface"},
    {"q": "Read packets from file capture.pcap", "a": "tshark -r capture.pcap", "e": "-r reads file"},
    {"q": "Capture only 10 packets", "a": "tshark -c 10", "e": "-c limits packets"},
    {"q": "Filter HTTP traffic", "a": "tshark -Y http", "e": "Display filter"},
    {"q": "Filter TCP port 80", "a": "tshark -Y \"tcp.port == 80\"", "e": "Use display filters"},
    {"q": "Write to file", "a": "tshark -w out.pcap", "e": "-w writes capture"},
    {"q": "Extract source IP", "a": "tshark -T fields -e ip.src", "e": "Field extraction"},
    {"q": "Extract src and dst IP", "a": "tshark -T fields -e ip.src -e ip.dst", "e": "Multiple fields"},
    {"q": "Capture DNS traffic", "a": "tshark -Y dns", "e": "Protocol filter"},
    {"q": "Capture ICMP traffic", "a": "tshark -Y icmp", "e": "Protocol filter"},
    {"q": "Filter packets > 100 bytes", "a": "tshark -Y \"frame.len > 100\"", "e": "Frame filter"},
    {"q": "Capture and save HTTP traffic", "a": "tshark -Y http -w http.pcap", "e": "Combine filter + write"},
    {"q": "Show JSON output", "a": "tshark -T json", "e": "Structured output"},
    {"q": "Follow TCP stream", "a": "tshark -z follow,tcp,ascii,0", "e": "Stream analysis"},
    {"q": "Filter SYN packets", "a": "tshark -Y \"tcp.flags.syn == 1\"", "e": "TCP flags"},
]

# -------------------------
# State
# -------------------------
if "progress" not in st.session_state:
    st.session_state.progress = {i: {"correct": 0, "mastered": False} for i in range(len(commands))}

# -------------------------
# Adaptive selection
# -------------------------
def get_question():
    weak = [i for i, v in st.session_state.progress.items() if not v["mastered"]]
    if not weak:
        weak = list(range(len(commands)))

    weights = [1 / (st.session_state.progress[i]["correct"] + 1) for i in weak]
    return random.choices(weak, weights=weights, k=1)[0]

if "current_q" not in st.session_state:
    st.session_state.current_q = get_question()

cmd = commands[st.session_state.current_q]

# -------------------------
# UI
# -------------------------
st.title("🔥 Tshark Infinite Trainer")

st.write("### 🧪 Task:")
st.write(cmd["q"])

user_input = st.text_input("Enter command:")

if st.button("Submit"):
    correct = user_input.strip() == cmd["a"].strip()

    if correct:
        st.success("✅ Correct!")
        st.session_state.progress[st.session_state.current_q]["correct"] += 1

        if st.session_state.progress[st.session_state.current_q]["correct"] >= 2:
            st.session_state.progress[st.session_state.current_q]["mastered"] = True
            st.info("🏆 Mastered!")

    else:
        st.error("❌ Incorrect")
        st.code(cmd["a"])
        st.info(cmd["e"])

        st.session_state.progress[st.session_state.current_q]["correct"] = max(
            0, st.session_state.progress[st.session_state.current_q]["correct"] - 1
        )

    # next question
    st.session_state.current_q = get_question()

# -------------------------
# Progress
# -------------------------
total = len(commands)
mastered = sum(1 for v in st.session_state.progress.values() if v["mastered"])

st.write(f"📊 Progress: {mastered}/{total} mastered")