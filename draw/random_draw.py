import csv
import random
import os

BASE = os.path.dirname(os.path.abspath(__file__))


# 1. 调查问卷抽奖
wenjuan_teams = []
with open(f"{BASE}/调查问卷的有效提交队伍.csv", "r", encoding="utf-8-sig") as f:
    for row in csv.DictReader(f):
        name = row["队伍名称"]
        track = row["赛道"]
        if name:
            wenjuan_teams.append((name, track))

print(f"\n【调查问卷】共 {len(wenjuan_teams)} 个有效队伍参与抽奖")
wenjuan_winners = random.sample(wenjuan_teams, 3)

print("\n🎉 调查问卷中奖队伍 🎉")
print("-" * 50)
for i, (name, track) in enumerate(wenjuan_winners, 1):
    print(f"  {i}. {name} ({track})")

# 2. WP提交抽奖
wp_teams = []
with open(f"{BASE}/WP的有效提交队伍.csv", "r", encoding="utf-8-sig") as f:
    for row in csv.DictReader(f):
        name = row["队伍名称"].strip()
        track = row["赛道"]
        if name:
            wp_teams.append((name, track))

print(f"\n【WP提交】共 {len(wp_teams)} 个有效队伍参与抽奖")
wp_winners = random.sample(wp_teams, 3)

print("\n🎉 WP提交中奖队伍 🎉")
print("-" * 50)
for i, (name, track) in enumerate(wp_winners, 1):
    print(f"  {i}. {name} ({track})")

print("\n" + "=" * 50)
