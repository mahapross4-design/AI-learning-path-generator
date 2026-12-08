# AI Learning Path Generator - DAS-AI-013

Student: Mahalakshmi P | Code: DAS015713
Task: AI-SS-013 | Domain: AI & Data Science

## What is this?
A personalized learning path generator using Q-Learning (Reinforcement Learning).
It takes a student's goal, skill, pace, learning style and known topics, and generates a step-by-step learning path.

## How Q-Learning Works
- State: Current topic
- Action: Next topic to learn
- Reward: +10 goal match, +5 style match, -8 per missing prerequisite, -3 per skill gap
- Update: Q(s,a) += alpha * [ r + gamma * max Q(s',a') - Q(s,a) ]
- Trained for 500 episodes with epsilon-greedy exploration.

## Features
- Student Profiling (goal, skill, pace, style, hours/day)
- Learning Content Database (13 topics)
- Prerequisite Checking
- Recommendation System
- Path Generation with Q-Values, Total Hours, Estimated Days

## How to Run
python -m pip install flask
python app.py
Open http://127.0.0.1:5000

## Demo
1. Enter profile (e.g. Name: Mahalakshmi, Goal: ML, Skill: 2)
2. Tick known topics
3. Click Generate - see personalized path

## Tech
Python, Flask, Q-Learning, HTML/CSS