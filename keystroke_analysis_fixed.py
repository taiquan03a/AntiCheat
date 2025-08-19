
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np
from datetime import datetime
import matplotlib.dates as mdates
import os

# Set plot styling
plt.style.use('ggplot')
sns.set_palette("deep")

# Đọc dữ liệu
df = pd.read_csv('Keystroke.csv')
df['timestamp'] = pd.to_datetime(df['timestamp'])

print(f"Đã đọc {len(df)} records từ Keystroke.csv")

# Tạo thư mục output
output_dir = 'keystroke_visuals'
os.makedirs(output_dir, exist_ok=True)

# 1. Key Distribution (Donut Chart)
plt.figure(figsize=(10, 8))
key_counts = df['keyPressed'].value_counts().head(10)
colors = plt.cm.Set3(np.linspace(0, 1, len(key_counts)))

plt.pie(key_counts.values, labels=key_counts.index, colors=colors, autopct='%1.1f%%', startangle=90)
plt.title('Top 10 Most Pressed Keys', fontsize=16, pad=20)

# Tạo donut chart
centre_circle = plt.Circle((0,0), 0.70, fc='white')
fig = plt.gcf()
fig.gca().add_artist(centre_circle)

plt.tight_layout()
plt.savefig(f'{output_dir}/key_distribution.png', dpi=300, bbox_inches='tight')
plt.close()

# 2. Typing Speed Analysis
plt.figure(figsize=(12, 6))
fig, ax = plt.subplots(figsize=(12, 6))

# Lọc dữ liệu có typing speed > 0
speed_data = df[df['typingSpeed'] > 0]

if len(speed_data) > 0:
    # Plot typing speed over time
    for user_id in speed_data['userId'].unique():
        user_data = speed_data[speed_data['userId'] == user_id]
        ax.plot(user_data['timestamp'], user_data['typingSpeed'], 
                marker='o', markersize=3, alpha=0.7, label=f'User {user_id}')
    
    ax.set_title('Typing Speed Over Time', fontsize=16, pad=20)
    ax.set_xlabel('Time', fontsize=14)
    ax.set_ylabel('Keystrokes per Second', fontsize=14)
    ax.legend()
    ax.grid(True, alpha=0.3)
    
    plt.tight_layout()
    plt.savefig(f'{output_dir}/typing_speed.png', dpi=300, bbox_inches='tight')
    plt.close()

# 3. Risk Score Distribution
plt.figure(figsize=(10, 6))
fig, ax = plt.subplots(figsize=(10, 6))

risk_data = df[df['riskScore'] > 0]['riskScore']
if len(risk_data) > 0:
    sns.histplot(risk_data, bins=20, kde=True, ax=ax)
    ax.set_title('Distribution of Risk Scores', fontsize=16, pad=20)
    ax.set_xlabel('Risk Score', fontsize=14)
    ax.set_ylabel('Frequency', fontsize=14)
    ax.grid(True, alpha=0.3)
    
    plt.tight_layout()
    plt.savefig(f'{output_dir}/risk_score_distribution.png', dpi=300, bbox_inches='tight')
    plt.close()

# 4. Typing Pattern Analysis
plt.figure(figsize=(10, 6))
fig, ax = plt.subplots(figsize=(10, 6))

pattern_counts = df['typingPattern'].value_counts()
colors = ['#2E8B57', '#FF6B6B', '#4ECDC4', '#45B7D1']

ax.bar(pattern_counts.index, pattern_counts.values, color=colors[:len(pattern_counts)])
ax.set_title('Typing Pattern Distribution', fontsize=16, pad=20)
ax.set_xlabel('Pattern Type', fontsize=14)
ax.set_ylabel('Count', fontsize=14)

# Thêm số liệu trên cột
for i, v in enumerate(pattern_counts.values):
    ax.text(i, v + 1, str(v), ha='center', va='bottom', fontweight='bold')

plt.tight_layout()
plt.savefig(f'{output_dir}/typing_patterns.png', dpi=300, bbox_inches='tight')
plt.close()

# 5. Cheating Detection Summary
plt.figure(figsize=(10, 6))
fig, ax = plt.subplots(figsize=(10, 6))

cheating_counts = df['isCheating'].value_counts()
colors = ['#2E8B57', '#FF6B6B']

ax.pie(cheating_counts.values, labels=['Normal', 'Suspicious'], colors=colors, autopct='%1.1f%%', startangle=90)
ax.set_title('Cheating Detection Summary', fontsize=16, pad=20)

plt.tight_layout()
plt.savefig(f'{output_dir}/cheating_summary.png', dpi=300, bbox_inches='tight')
plt.close()

print("Đã tạo tất cả visualizations!")
print(f"Files được lưu trong thư mục: {output_dir}")

# In thống kê
print(f"\nThống kê:")
print(f"- Tổng records: {len(df)}")
print(f"- Records có typingSpeed > 0: {len(df[df['typingSpeed'] > 0])}")
print(f"- Records có riskScore > 0: {len(df[df['riskScore'] > 0])}")
print(f"- Records được đánh dấu cheating: {len(df[df['isCheating'] == True])}")
print(f"- Tỷ lệ suspicious: {len(df[df['isCheating'] == True]) / len(df) * 100:.2f}%")
