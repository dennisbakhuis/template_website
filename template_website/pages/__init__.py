"""Module holding all pages for the website."""

from .home import page_home
from .about import page_about
from .blog import page_blog, page_blog_post
from .contact import page_contact
from .not_found import page_not_found

__all__ = [
    "page_home",
    "page_about",
    "page_blog",
    "page_blog_post",
    "page_contact",
    "page_not_found",
]
