````md id="2jlwmz"
# Air Mouse Project

[🇰🇷 Korean](#-korean) | [🇺🇸 English](#-english)

---

# 🇺🇸 English

## Overview

AI-based virtual mouse system using MediaPipe hand tracking and OpenCV.

This project converts real-time hand gestures captured through a webcam into mouse interactions such as cursor movement, clicking, double-clicking, right-clicking, and scrolling.

---

## Features

- 🖐 Palm-based cursor movement
- 👆 Thumb + Index finger → Left Click
- 🖕 Thumb + Middle finger → Double Click
- 💍 Thumb + Ring finger → Right Click
- 🤏 Thumb + Pinky finger → Scroll
- 🤙 Pinky finger only → Exit Program

---

## Tech Stack

- Python
- OpenCV
- MediaPipe
- PyAutoGUI
- NumPy

---

## Project Structure

```bash
AirMouseProject/
│
├── air_mouse.py
├── requirements.txt
├── README.md
└── .gitignore
````

---

## Virtual Environment Setup

### Create Virtual Environment

```bash
python -m venv mouse
```

### Activate Virtual Environment

#### Windows

```bash
mouse\Scripts\activate
```

#### Mac/Linux

```bash
source mouse/bin/activate
```

---

## Installation

Install required libraries:

```bash
pip install -r requirements.txt
```

---

## Run

```bash
python air_mouse.py
```

---

## Gesture Controls

| Gesture        | Action       |
| -------------- | ------------ |
| Palm Movement  | Cursor Move  |
| Thumb + Index  | Left Click   |
| Thumb + Middle | Double Click |
| Thumb + Ring   | Right Click  |
| Thumb + Pinky  | Scroll       |
| Pinky Only     | Exit Program |

---

## Technical Highlights

* Real-time hand landmark tracking using MediaPipe
* ROI-based coordinate interpolation
* Palm-centered cursor movement
* Gesture recognition using normalized finger distance
* Cursor smoothing algorithm
* Webcam-based human-computer interaction system

---

## Requirements

* Python 3.10+
* Webcam
* Windows / Mac / Linux

---

# 🇰🇷 Korean

## 프로젝트 소개

MediaPipe 손 추적과 OpenCV를 활용한 AI 기반 에어 마우스 프로젝트입니다.

웹캠을 통해 손 제스처를 실시간으로 인식하여 마우스 이동, 클릭, 더블클릭, 우클릭, 스크롤 등의 기능을 수행합니다.

---

## 주요 기능

* 🖐 손바닥 기반 마우스 이동
* 👆 엄지 + 검지 → 좌클릭
* 🖕 엄지 + 중지 → 더블클릭
* 💍 엄지 + 약지 → 우클릭
* 🤏 엄지 + 새끼 → 스크롤
* 🤙 새끼손가락만 펴기 → 프로그램 종료

---

## 사용 기술

* Python
* OpenCV
* MediaPipe
* PyAutoGUI
* NumPy

---

## 프로젝트 구조

```bash
AirMouseProject/
│
├── air_mouse.py
├── requirements.txt
├── README.md
└── .gitignore
```

---

## 가상환경 설정 방법

### 가상환경 생성

```bash
python -m venv mouse
```

### 가상환경 활성화

#### Windows

```bash
mouse\Scripts\activate
```

#### Mac/Linux

```bash
source mouse/bin/activate
```

---

## 라이브러리 설치

```bash
pip install -r requirements.txt
```

---

## 실행 방법

```bash
python air_mouse.py
```

---

## 제스처 조작 방식

| 제스처       | 동작     |
| --------- | ------ |
| 손바닥 이동    | 마우스 이동 |
| 엄지 + 검지   | 좌클릭    |
| 엄지 + 중지   | 더블클릭   |
| 엄지 + 약지   | 우클릭    |
| 엄지 + 새끼   | 스크롤    |
| 새끼손가락만 펴기 | 종료     |

---

## 기술적 특징

* MediaPipe 기반 실시간 손 랜드마크 추적
* ROI 기반 좌표 보간
* 손바닥 중심 커서 이동 방식
* 손 크기 정규화 기반 제스처 거리 계산
* 커서 스무딩 알고리즘 적용
* 웹캠 기반 Human-Computer Interaction 시스템 구현

---

## 실행 환경

* Python 3.10+
* Webcam 필요
* Windows / Mac / Linux 지원

---


## Author

GitHub:
https://github.com/metaphor327

```
```
