#!/usr/bin/env python3
"""
Fashion Photography Gallery - Auto Updater
每天从 Pinterest 自动抓取时尚摄影图片并更新画廊
"""

import json
import os
from datetime import datetime

# 图片数据文件路径
DATA_FILE = os.path.join(os.path.dirname(__file__), 'photos_data.json')
HTML_TEMPLATE = os.path.join(os.path.dirname(__file__), 'template.html')
OUTPUT_HTML = os.path.join(os.path.dirname(__file__), 'index.html')


def load_photos():
    """加载现有图片数据"""
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, 'r', encoding='utf-8') as f:
            return json.load(f)
    return []


def save_photos(photos):
    """保存图片数据"""
    with open(DATA_FILE, 'w', encoding='utf-8') as f:
        json.dump(photos, f, ensure_ascii=False, indent=2)


def generate_html(photos):
    """生成 HTML 文件"""
    photos_json = json.dumps(photos, ensure_ascii=False)
    
    html = f'''<!DOCTYPE html>
<html lang="zh-CN">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>时尚摄影画廊 | Fashion Photography Gallery</title>
    <style>
        * {{
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }}
        
        body {{
            font-family: 'Helvetica Neue', Arial, sans-serif;
            background: #0a0a0a;
            color: #fff;
            min-height: 100vh;
        }}
        
        header {{
            text-align: center;
            padding: 60px 20px 40px;
            background: linear-gradient(180deg, #1a1a1a 0%, #0a0a0a 100%);
        }}
        
        h1 {{
            font-size: 2.5rem;
            font-weight: 300;
            letter-spacing: 8px;
            text-transform: uppercase;
            margin-bottom: 10px;
            background: linear-gradient(135deg, #fff 0%, #888 100%);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
            background-clip: text;
        }}
        
        .subtitle {{
            color: #666;
            font-size: 0.9rem;
            letter-spacing: 3px;
        }}
        
        .date {{
            color: #888;
            margin-top: 20px;
            font-size: 0.85rem;
            letter-spacing: 2px;
        }}
        
        .gallery {{
            display: grid;
            grid-template-columns: repeat(auto-fill, minmax(300px, 1fr));
            gap: 20px;
            padding: 40px;
            max-width: 1600px;
            margin: 0 auto;
        }}
        
        .photo-card {{
            position: relative;
            overflow: hidden;
            border-radius: 8px;
            aspect-ratio: 3/4;
            background: #111;
            transition: transform 0.4s ease, box-shadow 0.4s ease;
        }}
        
        .photo-card:hover {{
            transform: translateY(-8px);
            box-shadow: 0 20px 40px rgba(0,0,0,0.5);
        }}
        
        .photo-card img {{
            width: 100%;
            height: 100%;
            object-fit: cover;
            transition: transform 0.5s ease;
        }}
        
        .photo-card:hover img {{
            transform: scale(1.05);
        }}
        
        .photo-overlay {{
            position: absolute;
            bottom: 0;
            left: 0;
            right: 0;
            padding: 30px 20px;
            background: linear-gradient(transparent, rgba(0,0,0,0.8));
            opacity: 0;
            transition: opacity 0.3s ease;
        }}
        
        .photo-card:hover .photo-overlay {{
            opacity: 1;
        }}
        
        .photo-overlay p {{
            font-size: 0.8rem;
            color: #ccc;
            line-height: 1.5;
        }}
        
        footer {{
            text-align: center;
            padding: 40px 20px;
            color: #444;
            font-size: 0.75rem;
            letter-spacing: 1px;
        }}
        
        footer a {{
            color: #666;
            text-decoration: none;
            transition: color 0.3s;
        }}
        
        footer a:hover {{
            color: #fff;
        }}
        
        @media (max-width: 768px) {{
            h1 {{
                font-size: 1.5rem;
                letter-spacing: 4px;
            }}
            
            .gallery {{
                grid-template-columns: repeat(auto-fill, minmax(250px, 1fr));
                padding: 20px;
                gap: 15px;
            }}
        }}
    </style>
</head>
<body>
    <header>
        <h1>Fashion</h1>
        <p class="subtitle">Photography Gallery</p>
        <p class="date" id="currentDate"></p>
    </header>
    
    <main class="gallery" id="gallery">
    </main>
    
    <footer>
        <p>每日更新 · Updated Daily</p>
        <p style="margin-top: 10px;">Images from <a href="https://www.pinterest.com" target="_blank">Pinterest</a></p>
    </footer>
    
    <script>
        // Fashion photography images data
        const photos = {photos_json};
        
        // Set current date
        const dateEl = document.getElementById('currentDate');
        const now = new Date();
        const options = {{ year: 'numeric', month: 'long', day: 'numeric', weekday: 'long' }};
        dateEl.textContent = now.toLocaleDateString('zh-CN', options);
        
        // Render photos
        const gallery = document.getElementById('gallery');
        photos.forEach((photo, index) => {{
            const card = document.createElement('div');
            card.className = 'photo-card';
            card.innerHTML = `
                <img src="${{photo.src}}" alt="${{photo.alt}}" loading="lazy">
                <div class="photo-overlay">
                    <p>${{photo.alt}}</p>
                </div>
            `;
            gallery.appendChild(card);
        }});
    </script>
</body>
</html>'''
    
    with open(OUTPUT_HTML, 'w', encoding='utf-8') as f:
        f.write(html)
    
    print(f"[{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}] 已更新 {len(photos)} 张图片")


if __name__ == '__main__':
    # 默认运行：加载现有数据并生成 HTML
    photos = load_photos()
    if photos:
        generate_html(photos)
    else:
        print("没有图片数据，请先运行抓取脚本")
