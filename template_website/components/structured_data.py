"""Structured data components for SEO optimization."""

import reflex as rx
from typing import Any
import json

from ..models.blog_post import BlogPostDict
from ..config import config


def organization_brand_schema() -> rx.Component:
    """
    Generate Organization JSON-LD structured data for brand identity.

    Returns
    -------
    rx.Component
        A script tag containing JSON-LD structured data.
    """
    org_data: dict[str, Any] = {
        "@context": "https://schema.org",
        "@type": "Organization",
        "name": "YourBrand",
        "url": config.site_url,
        "logo": f"{config.site_url}/images/shared/logo.svg",
        "description": "YourBrand provides professional services tailored to your needs.",
    }

    json_ld = json.dumps(org_data, ensure_ascii=False, indent=2)

    return rx.el.script(
        json_ld,
        type="application/ld+json",
    )


def organization_schema() -> rx.Component:
    """
    Generate Organization JSON-LD structured data.

    Returns
    -------
    rx.Component
        A script tag containing JSON-LD structured data.
    """

    org_data: dict[str, Any] = {
        "@context": "https://schema.org",
        "@type": "Organization",
        "name": "YourBrand",
        "url": config.site_url,
        "logo": f"{config.site_url}/images/shared/logo.svg",
        "image": f"{config.site_url}/images/shared/logo.svg",
        "availableLanguage": config.supported_languages,
    }

    json_ld = json.dumps(org_data, ensure_ascii=False, indent=2)

    return rx.el.script(
        json_ld,
        type="application/ld+json",
    )


def article_schema(post: BlogPostDict, language: str) -> rx.Component:
    """
    Generate Article JSON-LD structured data for blog posts.

    Parameters
    ----------
    post : dict
        The blog post dictionary to generate schema for
    language : str
        Language code (e.g., "en" or "nl")

    Returns
    -------
    rx.Component
        A script tag containing JSON-LD Article structured data
    """
    base_url = config.site_url

    full_url = f"{base_url}/{language}/blog/{post['slug']}/"
    image_url = f"{base_url}{post['thumbnail_fallback']}"
    words = post["content"].split()
    snippet_words = words[:200] if len(words) > 200 else words
    article_snippet = " ".join(snippet_words)
    article_snippet = (
        article_snippet.replace("#", "").replace("*", "").replace("!", "").strip()
    )

    article_data: dict[str, Any] = {
        "@context": "https://schema.org",
        "@type": "BlogPosting",
        "headline": post["title"],
        "description": post["summary"],
        "articleBody": article_snippet,
        "image": {
            "@type": "ImageObject",
            "url": image_url,
            "caption": post["thumbnail_alt"],
        },
        "datePublished": post["datetime_iso"],
        "dateModified": post["datetime_iso"],
        "author": {
            "@type": "Person",
            "name": post.get("author", "YourBrand") or "YourBrand",
            "url": base_url,
        },
        "publisher": {
            "@type": "Organization",
            "name": "YourBrand",
            "url": base_url,
            "logo": {
                "@type": "ImageObject",
                "url": f"{base_url}/images/shared/logo.svg",
            },
        },
        "mainEntityOfPage": {"@type": "WebPage", "@id": full_url},
        "url": full_url,
        "inLanguage": language,
    }

    word_count = len(post["content"].split())
    if word_count > 0:
        article_data["wordCount"] = word_count

    if post.get("category"):
        article_data["articleSection"] = post["category"]

    json_ld = json.dumps(article_data, ensure_ascii=False, indent=2)

    return rx.el.script(
        json_ld,
        type="application/ld+json",
    )


def breadcrumb_schema(items: list[dict[str, str]]) -> rx.Component:
    """Generate BreadcrumbList JSON-LD structured data for navigation hierarchy.

    Parameters
    ----------
    items : list[dict[str, str]]
        List of breadcrumb items, each with 'name' and 'url' keys.
        Items should be in order from root to current page.

    Returns
    -------
    rx.Component
        A script tag containing JSON-LD BreadcrumbList structured data.
    """
    breadcrumb_data: dict[str, Any] = {
        "@context": "https://schema.org",
        "@type": "BreadcrumbList",
        "itemListElement": [
            {
                "@type": "ListItem",
                "position": idx + 1,
                "name": item["name"],
                "item": item["url"],
            }
            for idx, item in enumerate(items)
        ],
    }

    json_ld = json.dumps(breadcrumb_data, ensure_ascii=False, indent=2)

    return rx.el.script(
        json_ld,
        type="application/ld+json",
    )
