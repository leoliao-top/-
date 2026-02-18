import numpy as np
import matplotlib.pyplot as plt
import matplotlib.animation as animation
from matplotlib.widgets import Slider, TextBox, Button
plt.rcParams['font.sans-serif'] = ['SimHei']#文字调整
# ================== 初始参数 ==================
A1_init = 1.0          # 右行波振幅
A2_init = 1.0          # 左行波振幅
λ1_init = 2.0          # 右行波波长
λ2_init = 2.0          # 左行波波长
T1_init = 2.0          # 右行波周期
T2_init = 2.0          # 左行波周期
L_init = 4.0           # 波源距离

# 动画参数
frames = 200           # 总帧数（用于决定时间步长）
current_t = 0.0        # 当前动画时间
paused = False         # 暂停状态

# 动态空间范围
x_min = -L_init / 2
x_max = L_init / 2
x = np.linspace(x_min, x_max, 500)

# ================== 创建图形 ==================
fig, ax = plt.subplots(figsize=(14, 7))
plt.subplots_adjust(bottom=0.5)   # 为所有控件留足空间

ax.set_xlim(x_min, x_max)
ax.set_ylim(-3.0, 3.0)
ax.set_xlabel('位置 x', fontsize=12)
ax.set_ylabel('位移 y', fontsize=12)
ax.set_title('波的叠加（可调参数、数据输入、暂停功能）', fontsize=14)
ax.grid(True, linestyle='--', alpha=0.6)
ax.axhline(0, color='gray', linewidth=0.8)

# 曲线
line_right, = ax.plot([], [], 'b--', linewidth=1.8, label='右行波')
line_left,  = ax.plot([], [], 'r--', linewidth=1.8, label='左行波')
line_sum,   = ax.plot([], [], 'k-', linewidth=2.5, label='合成波')

# 波源标记
source_left, = ax.plot([x_min], [0], 'bo', markersize=10, label='左波源', zorder=5)
source_right, = ax.plot([x_max], [0], 'ro', markersize=10, label='右波源', zorder=5)

# 节点和腹点（仅当满足驻波条件时显示）
node_line, = ax.plot([], [], 'ko', markersize=7, alpha=0.8, label='节点 (波节)')
anti_line, = ax.plot([], [], 's', color='lightgray', markersize=6, alpha=0.7, label='腹点 (波腹)')

# 时间与状态提示
time_text = ax.text(0.02, 0.95, '', transform=ax.transAxes, fontsize=12,
                    verticalalignment='top', bbox=dict(facecolor='white', alpha=0.8))
status_text = ax.text(0.02, 0.88, '', transform=ax.transAxes, fontsize=10, color='green',
                      verticalalignment='top', bbox=dict(facecolor='#f0f0f0', alpha=0.8))
ax.legend(loc='upper right', fontsize=10)

# ================== 创建滑块 ==================
axcolor = 'lightgoldenrodyellow'
# 右行波滑块
ax_amp1 = plt.axes([0.15, 0.40, 0.30, 0.03], facecolor=axcolor)
ax_lam1 = plt.axes([0.15, 0.36, 0.30, 0.03], facecolor=axcolor)
ax_per1 = plt.axes([0.15, 0.32, 0.30, 0.03], facecolor=axcolor)
# 左行波滑块
ax_amp2 = plt.axes([0.55, 0.40, 0.30, 0.03], facecolor=axcolor)
ax_lam2 = plt.axes([0.55, 0.36, 0.30, 0.03], facecolor=axcolor)
ax_per2 = plt.axes([0.55, 0.32, 0.30, 0.03], facecolor=axcolor)
# 波源距离滑块
ax_dist = plt.axes([0.35, 0.23, 0.30, 0.03], facecolor=axcolor)

s_amp1 = Slider(ax_amp1, '右波 A1', 0.1, 3.0, valinit=A1_init, color='blue')
s_lam1 = Slider(ax_lam1, '右波 λ1', 0.5, 4.0, valinit=λ1_init, color='blue')
s_per1 = Slider(ax_per1, '右波 T1', 0.5, 4.0, valinit=T1_init, color='blue')
s_amp2 = Slider(ax_amp2, '左波 A2', 0.1, 3.0, valinit=A2_init, color='red')
s_lam2 = Slider(ax_lam2, '左波 λ2', 0.5, 4.0, valinit=λ2_init, color='red')
s_per2 = Slider(ax_per2, '左波 T2', 0.5, 4.0, valinit=T2_init, color='red')
s_dist = Slider(ax_dist, '距离 L', 1.0, 8.0, valinit=L_init, color='green')

# ================== 创建文本框 ==================
# 右行波文本框
ax_txt_amp1 = plt.axes([0.46, 0.40, 0.04, 0.03])
ax_txt_lam1 = plt.axes([0.46, 0.36, 0.04, 0.03])
ax_txt_per1 = plt.axes([0.46, 0.32, 0.04, 0.03])
# 左行波文本框
ax_txt_amp2 = plt.axes([0.86,0.40,0.04,0.03])
ax_txt_lam2 = plt.axes([0.86, 0.36, 0.04, 0.03])
ax_txt_per2 = plt.axes([0.86, 0.32, 0.04, 0.03])
# 距离文本框
ax_txt_dist = plt.axes([0.66, 0.23, 0.06, 0.03])

txt_amp1 = TextBox(ax_txt_amp1, '', initial=str(A1_init))
txt_lam1 = TextBox(ax_txt_lam1, '', initial=str(λ1_init))
txt_per1 = TextBox(ax_txt_per1, '', initial=str(T1_init))
txt_amp2 = TextBox(ax_txt_amp2, '', initial=str(A2_init))
txt_lam2 = TextBox(ax_txt_lam2, '', initial=str(λ2_init))
txt_per2 = TextBox(ax_txt_per2, '', initial=str(T2_init))
txt_dist = TextBox(ax_txt_dist, '', initial=str(L_init))

# ================== 创建暂停按钮 ==================
ax_button = plt.axes([0.8, 0.12, 0.1, 0.04])
button = Button(ax_button, '暂停', color='lightblue', hovercolor='0.9')

# ================== 辅助函数 ==================
def is_standing_wave():
    lam1 = s_lam1.val
    lam2 = s_lam2.val
    T1 = s_per1.val
    T2 = s_per2.val
    return abs(lam1 - lam2) < 1e-6 and abs(T1 - T2) < 1e-6

def update_nodes_antinodes(xmin, xmax, lam):
    half_lam = lam / 2.0
    n_min = int(np.ceil(xmin / half_lam))
    n_max = int(np.floor(xmax / half_lam))
    node_x = np.array([n * half_lam for n in range(n_min, n_max+1)])
    node_line.set_data(node_x, np.zeros_like(node_x))

    n_anti_min = n_min - 1
    n_anti_max = n_max + 1
    anti_x = np.array([(n + 0.5) * half_lam for n in range(n_anti_min, n_anti_max+1)])
    anti_x = anti_x[(anti_x >= xmin) & (anti_x <= xmax)]
    anti_line.set_data(anti_x, np.zeros_like(anti_x))

# 全局变量用于x范围
current_xmin = x_min
current_xmax = x_max
current_x = x

# ================== 滑块回调 ==================
def slider_update(val):
    global current_xmin, current_xmax, current_x

    L = s_dist.val
    new_xmin = -L / 2
    new_xmax = L / 2

    if new_xmin != current_xmin or new_xmax != current_xmax:
        current_xmin = new_xmin
        current_xmax = new_xmax
        current_x = np.linspace(current_xmin, current_xmax, 500)
        ax.set_xlim(current_xmin, current_xmax)
        source_left.set_data([current_xmin], [0])
        source_right.set_data([current_xmax], [0])

    A1 = s_amp1.val
    A2 = s_amp2.val
    max_A = max(A1, A2)
    ax.set_ylim(-2.5 * max_A, 2.5 * max_A)

    if is_standing_wave():
        lam = s_lam1.val
        update_nodes_antinodes(current_xmin, current_xmax, lam)
        node_line.set_visible(True)
        anti_line.set_visible(True)
        status_text.set_text('✓ 驻波条件满足 (节点/腹点已显示)')
    else:
        node_line.set_visible(False)
        anti_line.set_visible(False)
        status_text.set_text('✗ 参数不同，未形成驻波')

    # 更新文本框
    txt_amp1.set_val(f"{s_amp1.val:.2f}")
    txt_lam1.set_val(f"{s_lam1.val:.2f}")
    txt_per1.set_val(f"{s_per1.val:.2f}")
    txt_amp2.set_val(f"{s_amp2.val:.2f}")
    txt_lam2.set_val(f"{s_lam2.val:.2f}")
    txt_per2.set_val(f"{s_per2.val:.2f}")
    txt_dist.set_val(f"{s_dist.val:.2f}")

    fig.canvas.draw_idle()

for s in [s_amp1, s_lam1, s_per1, s_amp2, s_lam2, s_per2, s_dist]:
    s.on_changed(slider_update)

# ================== 文本框回调 ==================
def submit_text(text, slider):
    try:
        val = float(text)
        if val < slider.valmin or val > slider.valmax:
            print(f"输入值 {val} 超出范围 [{slider.valmin}, {slider.valmax}]，已忽略")
            slider_update(None)
            return
        slider.set_val(val)
    except ValueError:
        print(f"无效输入: {text}，请输入数字")
        slider_update(None)

txt_amp1.on_submit(lambda text: submit_text(text, s_amp1))
txt_lam1.on_submit(lambda text: submit_text(text, s_lam1))
txt_per1.on_submit(lambda text: submit_text(text, s_per1))
txt_amp2.on_submit(lambda text: submit_text(text, s_amp2))
txt_lam2.on_submit(lambda text: submit_text(text, s_lam2))
txt_per2.on_submit(lambda text: submit_text(text, s_per2))
txt_dist.on_submit(lambda text: submit_text(text, s_dist))

# ================== 按钮回调 ==================
def toggle_pause(event):
    global paused
    paused = not paused
    button.label.set_text('播放' if paused else '暂停')
button.on_clicked(toggle_pause)

# 初始化显示
slider_update(None)

# ================== 动画函数 ==================
def animate(frame):
    global current_t, paused

    A1 = s_amp1.val
    λ1 = s_lam1.val
    T1 = s_per1.val
    A2 = s_amp2.val
    λ2 = s_lam2.val
    T2 = s_per2.val
    T_max = max(T1, T2)

    if not paused:
        # 每帧增加的时间步长 = T_max / frames，使得一个完整周期正好用 frames 帧
        current_t += T_max / frames
        if current_t >= T_max:
            current_t -= T_max  # 周期性取模

    k1 = 2 * np.pi / λ1
    ω1 = 2 * np.pi / T1
    k2 = 2 * np.pi / λ2
    ω2 = 2 * np.pi / T2

    y_right = A1 * np.sin(k1 * current_x - ω1 * current_t)
    y_left  = A2 * np.sin(k2 * current_x + ω2 * current_t)
    y_sum   = y_right + y_left

    line_right.set_data(current_x, y_right)
    line_left.set_data(current_x, y_left)
    line_sum.set_data(current_x, y_sum)
    time_text.set_text(f't = {current_t:.2f} s')

    return line_right, line_left, line_sum, time_text, node_line, anti_line, source_left, source_right

ani = animation.FuncAnimation(fig, animate, frames=frames,
                              interval=30, blit=False)

plt.tight_layout()
plt.show()