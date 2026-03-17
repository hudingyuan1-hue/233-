#!/usr/bin/env python3
"""
生成带 Logo 的二维码脚本
用于实体名片印刷
"""

import qrcode
from qrcode.image.styledpil import StyledPilImage
from qrcode.image.styles.moduledrawers import RoundedModuleDrawer
from qrcode.image.styles.colormasks import SolidFillColorMask
from PIL import Image, ImageDraw
import os

# ============ 配置区域 ============
# 你的网站链接
WEBSITE_URL = "https://你的网站.vercel.app"

# Logo 图片路径（放在脚本同目录下）
# 可以是 PNG/JPG，建议使用透明背景的 PNG
LOGO_PATH = "logo.png"

# 输出文件名
OUTPUT_FILE = "qrcode_with_logo.png"

# 二维码颜色（RGB）
QR_COLOR = (0, 243, 255)  # Electric Blue #00f3ff

# 背景颜色（RGB）
BG_COLOR = (5, 5, 5)  # 炭黑色 #050505

# 二维码尺寸（像素）
QR_SIZE = 800
# =================================


def create_qr_with_logo():
    """生成带 Logo 的二维码"""
    
    # 创建二维码对象
    qr = qrcode.QRCode(
        version=None,  # 自动版本
        error_correction=qrcode.constants.ERROR_CORRECT_H,  # 高容错率，允许 Logo 遮挡更多
        box_size=10,
        border=4,
    )
    
    qr.add_data(WEBSITE_URL)
    qr.make(fit=True)
    
    # 生成二维码图像（圆角模块）
    qr_img = qr.make_image(
        image_factory=StyledPilImage,
        module_drawer=RoundedModuleDrawer(),
        color_mask=SolidFillColorMask(back_color=0, front_color=QR_COLOR),
        embeded_image_path=LOGO_PATH if os.path.exists(LOGO_PATH) else None
    )
    
    # 转换为 RGBA 模式
    qr_img = qr_img.convert("RGBA")
    
    # 如果有 Logo，叠加 Logo
    if os.path.exists(LOGO_PATH):
        logo = Image.open(LOGO_PATH).convert("RGBA")
        
        # Logo 大小为二维码的 20%
        logo_size = int(QR_SIZE * 0.20)
        logo = logo.resize((logo_size, logo_size), Image.Resampling.LANCZOS)
        
        # 创建圆形 Logo（可选）
        # logo = create_circular_logo(logo, logo_size)
        
        # 计算居中位置
        pos = ((QR_SIZE - logo_size) // 2, (QR_SIZE - logo_size) // 2)
        
        # 创建一个带透明度的层来增强 Logo
        overlay = Image.new('RGBA', QR_SIZE, (0, 0, 0, 0))
        draw = ImageDraw.Draw(overlay)
        
        # 在 Logo 背后添加白色圆形背景（增强对比度）
        center = (pos[0] + logo_size // 2, pos[1] + logo_size // 2)
        radius = logo_size // 2 + 10
        draw.ellipse(
            [center[0] - radius, center[1] - radius, 
             center[0] + radius, center[1] + radius],
            fill=(5, 5, 5, 255)
        )
        
        # 合并背景
        qr_img = Image.alpha_composite(qr_img, overlay)
        
        # 粘贴 Logo
        qr_img.paste(logo, pos, logo)
    
    # 保存结果
    qr_img.save(OUTPUT_FILE, "PNG", quality=95)
    print(f"✅ 二维码已生成: {OUTPUT_FILE}")
    print(f"🔗 链接: {WEBSITE_URL}")


def create_circular_logo(logo, size):
    """创建圆形 Logo（带透明边框）"""
    # 创建圆形遮罩
    mask = Image.new('L', (size, size), 0)
    draw = ImageDraw.Draw(mask)
    draw.ellipse((0, 0, size, size), fill=255)
    
    # 应用遮罩
    output = Image.new('RGBA', (size, size), (0, 0, 0, 0))
    output.paste(logo, (0, 0))
    output.putalpha(mask)
    
    return output


if __name__ == "__main__":
    print("=" * 40)
    print("   名片二维码生成器")
    print("=" * 40)
    print()
    
    # 检查依赖
    try:
        from PIL import Image
    except ImportError:
        print("❌ 缺少 Pillow 库，请运行:")
        print("   pip install pillow qrcode")
        exit(1)
    
    try:
        import qrcode
    except ImportError:
        print("❌ 缺少 qrcode 库，请运行:")
        print("   pip install qrcode[pil]")
        exit(1)
    
    print(f"📌 网站: {WEBSITE_URL}")
    print()
    
    # 运行生成
    create_qr_with_logo()
    
    print()
    print("=" * 40)
    print("💡 小贴士:")
    print("   - 确保 logo.png 放在脚本同目录")
    print("   - Logo 建议使用 200x200 以上的透明 PNG")
    print("   - 生成的 PNG 可直接用于印刷")
    print("=" * 40)
