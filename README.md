<div align="center">
  
# 🎓 StudyNexus
**A Next-Generation Academic Concierge Agent**

[![React](https://img.shields.io/badge/React-20232A?style=for-the-badge&logo=react&logoColor=61DAFB)](#)
[![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)](#)
[![Vite](https://img.shields.io/badge/Vite-B73BFE?style=for-the-badge&logo=vite&logoColor=FFD62E)](#)

*An intelligent, secure student dashboard designed to streamline academic life by integrating live schedule tracking, dynamic grade calculation, and an immersive distraction-free Pomodoro study mode.*
</div>

---

## 🚀 The Problem
For students juggling rigorous engineering curriculums (like at COEP), keeping track of classes, deadlines, and grades across disconnected tools leads to cognitive overload. Furthermore, when it's time to actually sit down and study, modern digital environments are littered with distractions.

## 💡 The Solution
**StudyNexus** is a secure, personal Concierge Agent designed to act as a student’s ultimate academic command center. Rather than a static web app, it utilizes an advanced **Agentic UI architecture** where an intelligent backend dynamically dictates the frontend structure based on the user's intent. 

---

## ✨ Key Features 

### 📊 Dynamic Academic Dashboard
- **Unified Overview:** Seamlessly integrates a live college timetable, upcoming exams, and active assignments into a single pane of glass.
- **Smart CGPA Tracker:** A dynamic calculator that allows students to input new course credits and grades, instantly updating their academic standing.
- **Fluid Task Management:** Interactive assignment tracking featuring satisfying, smooth micro-animations for task completion to boost dopamine and productivity.

### 🌑 Immersive 'Study Mode'
- At the click of a button, the entire dashboard strips away into an immersive, pitch-black, full-screen Pomodoro environment. 
- It features a real-time clock and an automated 25-minute buzzer, physically enforcing a distraction-free deep work zone.

### 🛡️ Secure Agentic Architecture
- **Server-Driven UI (A2UI):** The frontend React application acts simply as a rendering engine. The Python backend agent computes the user's state and streams down dynamic UI components.
- **Policy Interception:** Built with security first. All backend tool calls route through a strict Policy Server to ensure adherence to privacy constraints and prevent PII leakage.

### 🎨 Premium Aesthetics
- The UI is designed to feel like a next-generation workspace, featuring premium frosted glassmorphism, floating layouts, and subtle neon ambient glows that create a stunning 3D spatial experience.

---

## 🛠️ Tech Stack
- **Frontend:** React, Vite, Vanilla CSS (Glassmorphism & Neon Design)
- **Backend:** Python, Built-in HTTP Server
- **Architecture:** Model Context Protocol (MCP) powered Agentic UI

---

## ⚙️ How to Run Locally

1. **Clone the repository:**
   ```bash
   git clone https://github.com/atharvpatil949-oss/StudyNexus-project.git
   cd StudyNexus-project
   ```

2. **Start the Backend:**
   Open a terminal and run the secure policy server and UI generator:
   ```bash
   python backend/server.py
   ```

3. **Start the Frontend:**
   Open a second terminal window in the `frontend` folder:
   ```bash
   cd frontend
   npm install
   npm run dev
   ```

4. **Experience the Magic:**
   Open your browser and navigate to `http://localhost:5173`. Click around and be sure to try **Study Mode**!

---
<div align="center">
  <i>Built for the modern student.</i>
</div>
