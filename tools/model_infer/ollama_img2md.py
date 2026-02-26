import ollama
import json
import os
from tqdm import tqdm
import time
import argparse

def set_seed(seed=42):
    import random
    import numpy as np
    import torch
    random.seed(seed)
    np.random.seed(seed)
    torch.manual_seed(seed)
    if torch.cuda.is_available():
        torch.cuda.manual_seed(seed)
        torch.backends.cudnn.benchmark = False
        torch.backends.cudnn.deterministic = True

def ollama_inference(image_path, prompt, model_name="glm-ocr:latest", max_tokens=32000, temperature=0.01):
    """
    使用Ollama进行图像到Markdown的推理
    
    Args:
        image_path (str): 图像文件路径
        prompt (str): 提示词
        model_name (str): Ollama模型名称
        max_tokens (int): 最大生成token数
        temperature (float): 温度参数
    
    Returns:
        tuple: (生成的文本, token数量, 耗时)
    """
    start_time = time.time()
    
    try:
        response = ollama.chat(
            model=model_name,
            messages=[
                {
                    "role": "user",
                    "content": prompt,
                    "images": [image_path]
                }
            ],
            options={
                "num_predict": max_tokens,
                "temperature": temperature,
                "top_p": 0.9,
                "repeat_penalty": 1.1
            }
        )
        
        end_time = time.time()
        output_content = response["message"]["content"]
        total_tokens = response.get("prompt_eval_count", 0) + response.get("eval_count", 0)
        elapsed_time = end_time - start_time
        
        return output_content, total_tokens, elapsed_time
        
    except Exception as e:
        print(f"处理图像 {image_path} 时出错: {str(e)}")
        return "", 0, 0

def main():
    parser = argparse.ArgumentParser(description="使用Ollama进行文档图像转Markdown")
    parser.add_argument("--input_dir", type=str, default="/home/shengyx/LLM/OCR/omni_data/images/images",
                       help="输入图像目录路径")
    parser.add_argument("--output_dir", type=str, default="/home/shengyx/LLM/OCR/OmniDocBench/glm_result",
                       help="输出Markdown文件目录路径")
    parser.add_argument("--model_name", type=str, default="glm-ocr:latest",
                       help="Ollama模型名称")
    parser.add_argument("--max_tokens", type=int, default=32000,
                       help="最大生成token数")
    parser.add_argument("--temperature", type=float, default=0,
                       help="温度参数")
    parser.add_argument("--seed", type=int, default=42,
                       help="随机种子")
    
    args = parser.parse_args()
    
    # 设置随机种子
    set_seed(args.seed)
    
    # 创建输出目录
    if not os.path.exists(args.output_dir):
        os.makedirs(args.output_dir)
    
    # 定义提示词
   # ... existing code ...
    # 定义提示词
    prompt = r'''You are an AI assistant specialized in converting PDF images to Markdown format. Please follow these instructions for the conversion:

1. Text Processing:
- Accurately recognize all text content in the PDF image without guessing or inferring.
- Convert the recognized text into Markdown format.
- Maintain the original document structure, including headings, paragraphs, lists, etc.

2. Mathematical Formula Processing:
- Convert all mathematical formulas to LaTeX format.
- Enclose inline formulas with \( \). For example: This is an inline formula \( E = mc^2 \)
- Enclose block formulas with \\[ \\]. For example: \[ \frac{-b \pm \sqrt{b^2 - 4ac}}{2a} \]

3. Table Processing:
- Convert tables to HTML format.
- Wrap the entire table with <table> and </table>.

4. Figure Handling:
- Ignore figures content in the PDF image. Do not attempt to describe or convert images.

5. Output Format:
- Ensure the output Markdown document has a clear structure with appropriate line breaks between elements.
- For complex layouts, try to maintain the original document's structure and format as closely as possible.
- IMPORTANT: Do NOT wrap the entire output in code blocks (```markdown or ```json). Output the raw Markdown content directly.
- Do NOT include any additional explanations, comments, or metadata.

Please strictly follow these guidelines to ensure accuracy and consistency in the conversion. Your task is to accurately convert the content of the PDF image into Markdown format without adding any extra explanations or comments.'''

    # 支持的图像扩展名
    image_extensions = ('.jpg', '.jpeg', '.png', '.gif', '.bmp', '.tiff', '.webp')
    
    # 统计变量
    total_processed = 0
    total_tokens = 0
    total_time = 0
    
    print(f"开始处理目录: {args.input_dir}")
    print(f"使用模型: {args.model_name}")
    print(f"输出目录: {args.output_dir}")
    
    # 遍历目录及其子目录下的所有文件
    for root, _, files in os.walk(args.input_dir):
        for name in tqdm(files, desc="Processing images"):
            if any(name.lower().endswith(ext) for ext in image_extensions):
                
                # 构建完整的文件路径
                image_path = os.path.join(root, name)
                
                # 提取出不包含文件后缀的文件名
                basename = os.path.splitext(name)[0]
                
                # 构建Markdown文件的完整路径
                markdown_file = os.path.join(args.output_dir, f"{basename}.md")

                # 如果markdown_file文件存在，则跳过
                if os.path.exists(markdown_file):
                    print(f"文件已存在，跳过: {markdown_file}")
                    continue
                
                try:
                    # 进行推理
                    output_text, tokens_used, processing_time = ollama_inference(
                        image_path=image_path,
                        prompt=prompt,
                        model_name=args.model_name,
                        max_tokens=args.max_tokens,
                        temperature=args.temperature
                    )
                    
                    # 保存结果
                    with open(markdown_file, 'w', encoding='utf-8') as file:
                        file.write(output_text)
                    
                    total_processed += 1
                    total_tokens += tokens_used
                    total_time += processing_time
                    
                    print(f"已保存: {markdown_file} (tokens: {tokens_used}, time: {processing_time:.2f}s)")
                    
                except Exception as e:
                    print(f"处理文件 {image_path} 失败: {str(e)}")
                    continue
    
    # 输出统计信息
    print("\n" + "="*50)
    print("处理完成!")
    print(f"总共处理文件数: {total_processed}")
    print(f"总token数: {total_tokens}")
    print(f"总耗时: {total_time:.2f}秒")
    print(f"平均每文件耗时: {total_time/total_processed:.2f}秒" if total_processed > 0 else "无文件处理")
    print("="*50)

if __name__ == "__main__":
    main()