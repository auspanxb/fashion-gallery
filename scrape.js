#!/usr/bin/env node
/**
 * Fashion Photography Scraper
 * 自动从 Pinterest 抓取时尚摄影图片
 */

const { execSync } = require('child_process');
const fs = require('fs');
const path = require('path');

const GALLERY_DIR = path.join(__dirname);
const DATA_FILE = path.join(GALLERY_DIR, 'photos_data.json');

function run(command) {
    return execSync(command, { encoding: 'utf-8', stdio: ['pipe', 'pipe', 'pipe'] });
}

async function scrape() {
    console.log('🔍 开始抓取时尚摄影图片...');
    
    try {
        // 打开 Pinterest
        run('agent-browser open "https://www.pinterest.com/search/pins/?q=fashion%20photography"');
        run('agent-browser wait 3000');
        run('agent-browser scroll down 800');
        run('agent-browser wait 2000');
        
        // 获取图片 URLs
        const result = run(`agent-browser eval "const imgs = Array.from(document.querySelectorAll('img[src*=\\'pinimg\\']')).filter(img => img.naturalWidth > 200).slice(0,10).map(img => ({src: img.src.replace(/236x/, \\'736x\\'), alt: img.alt ? img.alt.substring(0,80) : \\'\\'})); JSON.stringify(imgs)"`);
        
        const photos = JSON.parse(result);
        
        // 保存数据
        fs.writeFileSync(DATA_FILE, JSON.stringify(photos, null, 2), 'utf-8');
        console.log(`✅ 已保存 ${photos.length} 张图片`);
        
        // 生成 HTML
        run(`cd ${GALLERY_DIR} && python3 updater.py`);
        
        // 关闭浏览器
        run('agent-browser close');
        
        console.log('✅ 每日更新完成！');
        process.exit(0);
    } catch (error) {
        console.error('❌ 抓取失败:', error.message);
        try {
            run('agent-browser close');
        } catch (e) {}
        process.exit(1);
    }
}

scrape();
