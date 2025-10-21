import requests
import json
from typing import Dict, Optional, Any


class SimpleApiClient:
    """简化版API请求客户端"""

    def __init__(self, base_url: str, timeout: int = 10):
        self.base_url = base_url.rstrip('/')
        self.timeout = timeout
        self.session = requests.Session()
        # 设置默认JSON请求头
        self.session.headers = {'Content-Type': 'application/json'}

    def _get_full_url(self, path: str) -> str:
        """拼接完整URL"""
        return f"{self.base_url}/{path.lstrip('/')}"

    def request(self,
                method: str,
                path: str,
                params: Optional[Dict[str, Any]] = None,
                data: Optional[Dict[str, Any]] = None,
                headers: Optional[Dict[str, str]] = None) -> Dict[str, Any]:
        """通用请求方法"""
        try:
            response = self.session.request(
                method=method.upper(),
                url=self._get_full_url(path),
                params=params,
                json=data,  # 统一使用json参数，自动处理序列化
                headers=headers,
                timeout=self.timeout
            )

            # 尝试解析响应
            try:
                resp_body = response.json()
            except:
                resp_body = response.text

            return {
                'success': True,
                'status_code': response.status_code,
                'data': resp_body,
                'url': response.url
            }

        except Exception as e:
            return {
                'success': False,
                'error': str(e)
            }

    # 快捷方法
    def get(self, path: str, params: Optional[Dict[str, Any]] = None, headers: Optional[Dict[str, str]] = None) -> Dict[
        str, Any]:
        return self.request('GET', path, params=params, headers=headers)

    def post(self, path: str, data: Optional[Dict[str, Any]] = None, headers: Optional[Dict[str, str]] = None) -> Dict[
        str, Any]:
        return self.request('POST', path, data=data, headers=headers)

    def put(self, path: str, data: Optional[Dict[str, Any]] = None, headers: Optional[Dict[str, str]] = None) -> Dict[
        str, Any]:
        return self.request('PUT', path, data=data, headers=headers)

    def delete(self, path: str, params: Optional[Dict[str, Any]] = None, headers: Optional[Dict[str, str]] = None) -> \
    Dict[str, Any]:
        return self.request('DELETE', path, params=params, headers=headers)


# 使用示例
if __name__ == "__main__":
    # 初始化客户端
    api = SimpleApiClient("https://jsonplaceholder.typicode.com")

    # GET请求
    get_resp = api.get("posts/1")
    print(f"GET状态: {'成功' if get_resp['success'] else '失败'}")
    if get_resp['success']:
        print(f"数据: {json.dumps(get_resp['data'], indent=2)[:100]}...")

    # POST请求
    post_data = {"title": "测试标题", "body": "测试内容", "userId": 1}
    post_resp = api.post("posts", post_data)
    print(f"\nPOST状态码: {post_resp['status_code']}")
    if post_resp['success']:
        print(f"返回ID: {post_resp['data'].get('id')}")
