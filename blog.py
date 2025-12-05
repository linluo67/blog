from datetime import datetime   
from typing import List, Optional   

class Post:   
    def __init__(self, title: str, content: str, author: str):   
        self.id = None   
        self.title = title   
        self.content = content   
        self.author = author   
        self.created_at = datetime.now()   
        self.updated_at = None   

class BlogManager:   
    def __init__(self):   
        self.posts = []   
        self.next_id = 1   

    def create_post(self, title: str, content: str, author: str) -> Post:   
        post = Post(title, content, author)   
        post.id = self.next_id   
        self.next_id += 1   
        self.posts.append(post)   
        return post   

    def get_post(self, post_id: int) -> Optional[Post]:   
        for post in self.posts:   
            if post.id == post_id:   
                return post   
        return None   

    def get_all_posts(self) -> List[Post]:   
        return sorted(self.posts, key=lambda p: p.created_at, reverse=True)   

    def update_post(self, post_id: int, title: str = None, content: str = None) -> bool:   
        post = self.get_post(post_id)   
        if not post:   
            return False   
        if title:   
            post.title = title   
        if content:   
            post.content = content   
        post.updated_at = datetime.now()   
        return True   

    def delete_post(self, post_id: int) -> bool:   
        post = self.get_post(post_id)   
        if post:   
            self.posts.remove(post)   
            return True   
        return False   

    def search_posts(self, keyword: str) -> List[Post]:   
        results = []   
        for post in self.posts:   
            if keyword.lower() in post.title.lower() or keyword.lower() in post.content.lower():   
                results.append(post)   
        return results   
