from ursina import *
import random
import math
import time # 時間を扱うモジュールを明示的に追加
from ursina.prefabs.first_person_controller import FirstPersonController
app = Ursina()

# 1. 空間の設定（宇宙のような暗闇に）
window.color = color.black
# EditorCamera() # マウスで自由に視点を動かせる魔法の1行
# 魔法の1行：これで自分がゲームの主人公になり、W・A・S・Dキーで歩ける！
player = FirstPersonController()
# 【追加】絶対に落ちない「巨大な床」を作る
ground = Entity(model='plane', scale=(50, 1, 50), color=color.dark_gray, collider='box', position=(0, -2, 0))
# 2. 1000個の「光るプラズマ粒子」を生成
particles = []
for i in range(1000):
    p = Entity(
        model='cube', 
        color=color.cyan, 
        scale=0.05, 
        position=(random.uniform(-2,2), random.uniform(-2,2), random.uniform(-2,2))
    )
    # 粒子ごとに適当な回転速度を持たせる
    p.rot_speed = random.uniform(100, 500)
    particles.append(p)

# 3. 毎フレーム実行される動き（ここで1億度の荒ぶりを表現）
def update():
    # 今の時間を取得（カッコ () が必須でした！）
    current_time = time.time() 
    
    for p in particles:
        # ドーナツ状に回転させる動き
        p.rotation_y += p.rot_speed * time.dt
        # 1億度の激しい熱運動（ランダムに震える）
        p.x += random.uniform(-0.02, 0.02)
        p.y += random.uniform(-0.02, 0.02)
        
        # エラーを直した色の変化コード！（current_time を使います）
        p.color = lerp(color.cyan, color.red, (math.sin(current_time * 5) + 1) / 2)

app.run()
