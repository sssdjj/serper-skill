#!/usr/bin/env python3
"""
Serper API Search Tool for OpenClaw
Search Google, News, Images, Videos, Places via Serper.dev API
"""
import os
import sys
import json
import http.client
import argparse
from typing import Dict, Any, Optional

# 强制使用 UTF-8 输出
sys.stdout.reconfigure(encoding='utf-8')
sys.stderr.reconfigure(encoding='utf-8')

def get_api_key() -> str:
    """Get Serper API key from environment variable"""
    api_key = os.getenv("SERPER_API_KEY")
    if not api_key:
        print("Error: SERPER_API_KEY environment variable not set")
        print("Get your API key from https://serper.dev")
        sys.exit(1)
    return api_key

def search(query: str, search_type: str = "search", num_results: int = 10, **kwargs) -> Dict[str, Any]:
    """
    Search via Serper API
    
    Args:
        query: Search query string
        search_type: Type of search (search, news, images, videos, places, maps)
        num_results: Number of results to return (max 100)
        **kwargs: Additional parameters for specific search types
    
    Returns:
        API response as dictionary
    """
    api_key = get_api_key()
    
    conn = http.client.HTTPSConnection("google.serper.dev")
    
    payload = {
        "q": query,
        "num": min(num_results, 100)
    }
    
    # Add additional parameters
    payload.update(kwargs)
    
    headers = {
        'X-API-KEY': api_key,
        'Content-Type': 'application/json'
    }
    
    endpoint = f"/{search_type}" if search_type != "search" else "/search"
    
    try:
        conn.request("POST", endpoint, json.dumps(payload), headers)
        res = conn.getresponse()
        data = res.read()
        return json.loads(data.decode("utf-8"))
    except Exception as e:
        print(f"Error making request: {str(e)}")
        sys.exit(1)
    finally:
        conn.close()

def format_results(results: Dict[str, Any], search_type: str) -> str:
    """Format search results for human-readable output"""
    output = []
    
    if search_type in ["search", "news"]:
        output.append(f"🔍 搜索结果：{results.get('searchParameters', {}).get('q', '')}\n")
        
        if search_type == "search":
            organic = results.get("organic", [])
            for i, result in enumerate(organic, 1):
                output.append(f"{i}. **{result.get('title', '无标题')}**")
                output.append(f"🔗 {result.get('link', '')}")
                output.append(f"📝 {result.get('snippet', '无摘要')}\n")
                
            # Add knowledge graph if exists
            knowledge_graph = results.get("knowledgeGraph")
            if knowledge_graph:
                output.append("📊 知识图谱：")
                output.append(f"**{knowledge_graph.get('title', '')}**")
                output.append(f"{knowledge_graph.get('description', '')}\n")
                
        elif search_type == "news":
            news = results.get("news", [])
            for i, result in enumerate(news, 1):
                output.append(f"{i}. **{result.get('title', '无标题')}**")
                output.append(f"🔗 {result.get('link', '')}")
                output.append(f"📅 {result.get('date', '')} | 来源：{result.get('source', '')}")
                output.append(f"📝 {result.get('snippet', '无摘要')}\n")
                
    elif search_type == "images":
        output.append(f"🖼️ 图片搜索结果：{results.get('searchParameters', {}).get('q', '')}\n")
        images = results.get("images", [])
        for i, result in enumerate(images[:10], 1):
            output.append(f"{i}. **{result.get('title', '无标题')}**")
            output.append(f"🔗 原图：{result.get('imageUrl', '')}")
            output.append(f"🌐 来源：{result.get('link', '')}\n")
            
    elif search_type == "videos":
        output.append(f"🎥 视频搜索结果：{results.get('searchParameters', {}).get('q', '')}\n")
        videos = results.get("videos", [])
        for i, result in enumerate(videos[:10], 1):
            output.append(f"{i}. **{result.get('title', '无标题')}**")
            output.append(f"🔗 视频链接：{result.get('link', '')}")
            output.append(f"📅 发布时间：{result.get('date', '')} | 平台：{result.get('source', '')}")
            output.append(f"📝 {result.get('snippet', '无摘要')}\n")
            
    elif search_type == "places":
        output.append(f"📍 地点搜索结果：{results.get('searchParameters', {}).get('q', '')}\n")
        places = results.get("places", [])
        for i, result in enumerate(places[:10], 1):
            output.append(f"{i}. **{result.get('title', '无标题')}**")
            output.append(f"⭐ 评分：{result.get('rating', '无评分')} | 📍 地址：{result.get('address', '无地址')}")
            output.append(f"📞 电话：{result.get('phoneNumber', '无电话')}\n")
    
    return "\n".join(output)

def main():
    parser = argparse.ArgumentParser(description="Serper API Search Tool for OpenClaw")
    parser.add_argument("query", help="Search query string")
    parser.add_argument("--type", "-t", default="search", 
                        choices=["search", "news", "images", "videos", "places", "maps"],
                        help="Type of search (default: search)")
    parser.add_argument("--num", "-n", type=int, default=10, 
                        help="Number of results (default: 10, max: 100)")
    parser.add_argument("--json", action="store_true", 
                        help="Output raw JSON instead of formatted text")
    parser.add_argument("--location", help="Location for search (e.g. 'Beijing, China')")
    parser.add_argument("--gl", help="Country code (e.g. 'cn' for China)")
    parser.add_argument("--hl", help="Language code (e.g. 'zh-CN' for Chinese)")
    
    args = parser.parse_args()
    
    # Build additional parameters
    kwargs = {}
    if args.location:
        kwargs["location"] = args.location
    if args.gl:
        kwargs["gl"] = args.gl
    if args.hl:
        kwargs["hl"] = args.hl
    
    # Perform search
    results = search(args.query, args.type, args.num, **kwargs)
    
    # Output results
    if args.json:
        print(json.dumps(results, ensure_ascii=False, indent=2))
    else:
        print(format_results(results, args.type))

if __name__ == "__main__":
    main()
