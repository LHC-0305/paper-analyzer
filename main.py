# 科研论文分析工具 —— 大二选导师加分项目
# 能跑！稳定！不报错！

import PyPDF2
import re
from collections import Counter

# 读取PDF
def get_pdf_text(path):
    text = ""
    try:
        with open(path, 'rb') as f:
            reader = PyPDF2.PdfReader(f)
            for page in reader.pages:
                text += page.extract_text() or ""
    except:
        return ""
    return text

# 清理英文单词
def get_words(text):
    text = re.sub(r'[^a-zA-Z ]', ' ', text)
    text = text.lower()
    words = text.split()
    stop = ['the','and','of','a','in','to','is','for','with','that','on','are','as','by','an','it','this','be','can']
    return [w for w in words if len(w) > 2 and w not in stop]

# 主程序
if __name__ == "__main__":
    print("=== 论文分析工具 ===")
    text = get_pdf_text("paper.pdf")
    
    if not text:
        print("❌ 读取PDF失败！")
    else:
        print("✅ PDF读取成功！")
        words = get_words(text)
        top = Counter(words).most_common(20)
        
        print("\n=== 高频关键词TOP20 ===")
        for w, c in top:
            print(f"{w}: {c}")
        
        print("\n🎉 运行成功！")