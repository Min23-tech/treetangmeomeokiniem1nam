import matplotlib.pyplot as plt
import matplotlib.patches as patches
from matplotlib.text import TextPath
import textwrap

# Cấu hình màu sắc và style
BG_COLOR = '#F5EBDC'  # Màu be nhạt
GRID_COLOR = '#FFFFFF' # Màu lưới trắng
TITLE_COLOR = '#2850B4' # Xanh đậm
BOX_COLOR = '#4169E1'   # Xanh hoàng gia
TEXT_COLOR = '#333333'

def create_slide_background(ax):
    """Tạo nền slide với lưới ô vuông"""
    ax.set_facecolor(BG_COLOR)
    ax.set_xlim(0, 16)
    ax.set_ylim(0, 9)
    
    # Vẽ lưới
    for i in range(17):
        ax.axvline(x=i, color=GRID_COLOR, linewidth=1, zorder=0)
    for i in range(10):
        ax.axhline(y=i, color=GRID_COLOR, linewidth=1, zorder=0)
    
    # Tắt trục
    ax.axis('off')

def draw_text_box(ax, x, y, width, height, title, content, fontsize=10):
    """Vẽ hộp nội dung có tiêu đề và văn bản chi tiết"""
    # Vẽ bóng đổ
    shadow = patches.FancyBboxPatch((x+0.1, y-height-0.1), width, height,
                                   boxstyle="round,pad=0.1",
                                   ec="none", fc="gray", alpha=0.2, zorder=1)
    ax.add_patch(shadow)
    
    # Vẽ hộp nền trắng
    box = patches.FancyBboxPatch((x, y-height), width, height,
                                boxstyle="round,pad=0.1",
                                ec=BOX_COLOR, fc="white", linewidth=2, zorder=2)
    ax.add_patch(box)
    
    # Vẽ tiêu đề hộp (Header)
    header_height = 0.8
    header = patches.FancyBboxPatch((x, y-header_height), width, header_height,
                                   boxstyle="round,pad=0.1",
                                   ec=BOX_COLOR, fc=BOX_COLOR, zorder=3)
    ax.add_patch(header)
    
    # Text tiêu đề
    ax.text(x + 0.2, y - 0.5, title, fontsize=12, fontweight='bold', color='white', zorder=4, va='center')
    
    # Text nội dung (xử lý xuống dòng)
    wrapped_text = textwrap.fill(content, width=int(width*8)) # Ước lượng độ rộng
    ax.text(x + 0.2, y - header_height - 0.2, wrapped_text, 
            fontsize=fontsize, color=TEXT_COLOR, zorder=4, va='top', wrap=True)

def create_slide(slide_num, title, subtitle, content_blocks):
    """Hàm chính để tạo từng slide"""
    fig, ax = plt.subplots(figsize=(16, 9))
    create_slide_background(ax)
    
    # Tiêu đề slide chính
    ax.text(0.5, 8.2, title, fontsize=24, fontweight='bold', color=TITLE_COLOR, ha='left')
    if subtitle:
        ax.text(0.5, 7.6, subtitle, fontsize=16, style='italic', color='#555555', ha='left')
    
    # Vẽ các khối nội dung
    for block in content_blocks:
        draw_text_box(ax, block['x'], block['y'], block['w'], block['h'], block['title'], block['text'], block.get('size', 10))
        
    plt.savefig(f'slide_{slide_num}.png', dpi=100, bbox_inches='tight', facecolor=BG_COLOR)
    plt.close()

# --- DỮ LIỆU NỘI DUNG CHI TIẾT (Full Text) ---

# Slide 1: Title
create_slide(1, "6. Role of Measurement of Inflation", "Policy Foundation, Financial Accuracy, and Socio-Fiscal Equity", [
    {'x': 4, 'y': 5, 'w': 8, 'h': 3, 'title': "Overview", 'text': 
     "The primary role of inflation measurement is to act as the data bedrock for a nation's monetary strategy.\n\n"
     "It guides Central Bank actions, stabilizes public expectations, and ensures financial contracts reflect real value.\n\n"
     "Three Key Pillars:\n1. Policy Foundation\n2. Financial Real Accounting\n3. Socio-Fiscal Equity"}
])

# Slide 2: Policy Foundation
create_slide(2, "6.1. Policy Foundation and Forecasting", "", [
    {'x': 1, 'y': 6.5, 'w': 6.5, 'h': 5, 'title': "6.1.1. Policy Objective & Credibility", 'text': 
     "- Policy Anchor: The measured rate defines the official target (specifically 2%).\n\n"
     "- Institutional Credibility: The CPI is the central metric to judge if the Fed meets its 'price stability mandate'.\n\n"
     "- The Trust Chain: Miss the 2% Target -> Break the Promise of Stability -> Lose the Public's Trust."},
     
    {'x': 8.5, 'y': 6.5, 'w': 6.5, 'h': 5, 'title': "6.1.2. Forecasting & Trigger", 'text': 
     "- Input for Forecasting: Central banks use 'Sticky-Price CPI' (items with slow price changes) as better predictors of future trends.\n\n"
     "- The Policy Trigger: The gap between measured rate and target acts as the trigger for intervention (raising rates).\n\n"
     "- Business Cycle Stability: Proactive adjustments prevent inflationary booms or deflationary busts."}
])

# Slide 3: Anchoring Expectations
create_slide(3, "6.1.3. Anchoring Expectations", "Reducing Uncertainty", [
    {'x': 1, 'y': 6.5, 'w': 14, 'h': 2.5, 'title': "The Critical Function", 'text': 
     "Managing the beliefs of households and firms about future prices to prevent self-fulfilling inflation. A stable measured rate is essential to anchor expectations."},
     
    {'x': 1, 'y': 3.5, 'w': 6.5, 'h': 3, 'title': "Impact on Financial Decisions", 'text': 
     "Stability drives effective decisions. Investors use predictability to make informed choices on long-term assets (bonds/stocks) rather than reacting to volatility.\n\n"
     "Stable Anchor -> Uncertainty Reduced -> Investors Plan with Confidence."},
     
    {'x': 8.5, 'y': 3.5, 'w': 6.5, 'h': 3, 'title': "Signal Filtering (Core Inflation)", 'text': 
     "Separates transient noise from the fundamental signal. Policymakers watch Core Inflation closely (excluding food/energy) to gauge underlying trends accurately."}
])

# Slide 4: Financial Role
create_slide(4, "6.2. Financial Role: Real Accounting", "Distinguishing Real vs. Nominal Value", [
    {'x': 1, 'y': 6.5, 'w': 7, 'h': 5, 'title': "6.2.1. Calculating Real GDP", 'text': 
     "- Deflating Nominal GDP: The GDP Deflator is used to remove price changes from Nominal GDP to derive Real GDP.\n\n"
     "- Purpose: Ensures assessment of actual goods/services produced.\n\n"
     "- Policy Effectiveness: Relying on nominal GDP during inflation leads to overestimation of economic health."},
     
    {'x': 9, 'y': 6.5, 'w': 6, 'h': 5, 'title': "6.2.2 & 6.2.3. Returns & Indexing", 'text': 
     "- Real Return Formula: Nominal Return - Measured Inflation = Real Return. Essential for assessing true purchasing power changes.\n\n"
     "- Indexing (TIPS): Treasury Inflation-Protected Securities principal is adjusted by CPI.\n\n"
     "- Financial Stability: Provides a transparent 'risk-free' benchmark for the market."}
])

# Slide 5: Socio-Fiscal Role
create_slide(5, "6.3. Socio-Fiscal Role: Equity", "Protecting Fairness in the System", [
    {'x': 1, 'y': 6.5, 'w': 4.5, 'h': 5, 'title': "6.3.1. Social Equity (COLAs)", 'text': 
     "- Statutory Mandate: CPI-W automatically adjusts Social Security benefits.\n\n"
     "- Goal: Guarantees payments maintain real purchasing power, preventing inflation from eroding living standards of retirees."},
     
    {'x': 6, 'y': 6.5, 'w': 4.5, 'h': 5, 'title': "6.3.2. Tax Brackets", 'text': 
     "- Preventing 'Bracket Creep': CPI adjusts tax brackets automatically.\n\n"
     "- Fiscal Fairness: Prevents hidden tax increases where inflation pushes nominal wages into higher brackets without real wealth increase."},
     
    {'x': 11, 'y': 6.5, 'w': 4, 'h': 5, 'title': "6.3.3. Fiscal Policy", 'text': 
     "- Coordination: Gov't adjusts spending/taxation to align with Monetary goals.\n\n"
     "- Budget Integrity: Prevents 'fiscal dominance' and manages cost of indexed debt."}
])

# Slide 6: Summary
create_slide(6, "Summary: The Three Pillars", "", [
    {'x': 2, 'y': 6, 'w': 3.5, 'h': 4, 'title': "1. Policy", 'text': 
     "The 'Compass'.\n\nActs as the anchor for Central Bank targets and credibility trigger."},
     
    {'x': 6.25, 'y': 6, 'w': 3.5, 'h': 4, 'title': "2. Financial", 'text': 
     "The 'Calculator'.\n\nFilters out noise to reveal Real GDP and Real Investment Returns."},
     
    {'x': 10.5, 'y': 6, 'w': 3.5, 'h': 4, 'title': "3. Social", 'text': 
     "The 'Shield'.\n\nProtects purchasing power (COLAs) and ensures tax fairness (Brackets)."}
])

print("Slides generated successfully.")