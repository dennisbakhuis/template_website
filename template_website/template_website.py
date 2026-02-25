"""Main application entry point for the Reflex web application."""

import reflex as rx
from typing import Any, Callable

from .models import BlogPostDict
from .pages import (
    page_home,
    page_about,
    page_blog,
    page_blog_post,
    page_contact,
    page_not_found,
)
from .utils import get_translation
from .translations import (
    PAGE_TITLES,
    PAGE_IMAGES,
    ROUTE_MAPPINGS,
    get_page_meta_tags,
    get_blog_post_meta_tags,
)
from .services.blog_service import load_all_blog_posts_dict
from .config import config
from .states.website_state import WebsiteState


app = rx.App(
    html_lang=config.default_language,
    stylesheets=[
        "https://cdnjs.cloudflare.com/ajax/libs/lato-font/3.0.0/css/lato-font.min.css",
        "https://cdnjs.cloudflare.com/ajax/libs/font-awesome/4.7.0/css/font-awesome.min.css",
        "/styles.css",
    ],
    style={
        "font-family": "Lato, ui-sans-serif, system-ui, sans-serif",
    },
)


def _wrap_with_lang_script(language: str, content: rx.Component) -> rx.Component:
    return rx.fragment(
        rx.html(f"<script>document.documentElement.lang = '{language}';</script>"),
        content,
    )


PAGE_COMPONENTS: dict[str, Callable] = {
    "home": page_home,
    "about": page_about,
    "contact": page_contact,
}

main_pages: list[tuple[str, str, str, Callable]] = []
for lang in config.supported_languages:
    lang_routes = ROUTE_MAPPINGS.get(lang, {})
    for page_key, route in lang_routes.items():
        if page_key in PAGE_COMPONENTS:
            main_pages.append((lang, page_key, route, PAGE_COMPONENTS[page_key]))

default_lang = config.default_language
default_redirects: list[tuple[str, str, str, Callable]] = [
    (default_lang, "home", "/", page_home),
    (default_lang, "about", "/about", page_about),
    (default_lang, "contact", "/contact", page_contact),
]
main_pages.extend(default_redirects)

for language, page_key, page_route, page in main_pages:
    page_image = PAGE_IMAGES.get(page_key)
    full_image_url = f"{config.site_url}{page_image}" if page_image else None

    priority = 1.0 if page_key == "home" else 0.6
    changefreq = "weekly" if page_key == "home" else "monthly"

    def make_page(
        page_func: Callable[..., rx.Component], lang: str
    ) -> Callable[[], rx.Component]:
        def _component() -> rx.Component:
            return _wrap_with_lang_script(lang, page_func(language=lang))

        return _component

    component_func = make_page(page, language)

    page_config: dict[str, Any] = {
        "component": component_func,
        "route": page_route,
        "title": get_translation(PAGE_TITLES, page_key, language),
        "meta": get_page_meta_tags(
            page_key, language, page_route, image_url=full_image_url
        ),
        "on_load": WebsiteState.sync_language,
        "context": {
            "sitemap": {
                "changefreq": changefreq,
                "priority": priority,
            }
        },
    }

    if full_image_url:
        page_config["image"] = full_image_url

    app.add_page(**page_config)

if config.blog_enabled:
    blog_posts = load_all_blog_posts_dict()

    for language in config.supported_languages:
        posts_for_lang = blog_posts.get(language, [])

        def make_blog_page(
            lang: str, posts_list: list[Any]
        ) -> Callable[[], rx.Component]:
            def _page() -> rx.Component:
                return _wrap_with_lang_script(
                    lang, page_blog(language=lang, posts=posts_list)
                )

            return _page

        blog_image = PAGE_IMAGES.get("blog")
        full_blog_image_url = (
            f"{config.site_url}{blog_image}" if blog_image else None
        )
        blog_route = ROUTE_MAPPINGS.get(language, {}).get("blog", f"/{language}/blog")

        blog_config: dict[str, Any] = {
            "component": make_blog_page(language, posts_for_lang),
            "route": blog_route,
            "title": get_translation(PAGE_TITLES, "blog", language),
            "meta": get_page_meta_tags(
                "blog", language, blog_route, image_url=full_blog_image_url
            ),
            "on_load": WebsiteState.sync_language,
            "context": {
                "sitemap": {
                    "changefreq": "weekly",
                    "priority": 0.8,
                }
            },
        }

        if full_blog_image_url:
            blog_config["image"] = full_blog_image_url

        app.add_page(**blog_config)

    app.add_page(
        component=lambda: _wrap_with_lang_script(
            default_lang,
            page_blog(
                language=default_lang, posts=blog_posts.get(default_lang, [])
            ),
        ),
        route="/blog",
        title=get_translation(PAGE_TITLES, "blog", default_lang),
        meta=get_page_meta_tags(
            "blog", default_lang, "/blog", image_url=full_blog_image_url
        ),
        on_load=WebsiteState.sync_language,
        context={
            "sitemap": {
                "changefreq": "weekly",
                "priority": 0.8,
            }
        },
    )

    for language, posts in blog_posts.items():
        for post in posts:
            slug = post["slug"]
            title = post["title"]

            blog_base = ROUTE_MAPPINGS.get(language, {}).get(
                "blog", f"/{language}/blog"
            )
            route = f"{blog_base}/{slug}"

            def make_blog_post_page(
                lang: str, post_data: BlogPostDict
            ) -> Callable[[], rx.Component]:
                def _page() -> rx.Component:
                    return _wrap_with_lang_script(
                        lang, page_blog_post(language=lang, post=post_data)
                    )

                return _page

            post_image = (
                f"{config.site_url}{post['thumbnail_fallback']}"
                if post.get("thumbnail_fallback")
                else None
            )

            post_config: dict[str, Any] = {
                "component": make_blog_post_page(language, post),
                "route": route,
                "title": title,
                "meta": get_blog_post_meta_tags(
                    post_title=post["title"],
                    post_summary=post["summary"],
                    language=language,
                    route=route,
                    story_number=post["story_number"],
                    all_blog_posts=blog_posts,
                    image_url=post_image,
                ),
                "on_load": WebsiteState.sync_language,
                "context": {
                    "sitemap": {
                        "changefreq": "monthly",
                        "priority": 0.7,
                    }
                },
            }

            if post_image:
                post_config["image"] = post_image

            app.add_page(**post_config)

not_found_image = PAGE_IMAGES.get("not_found")
full_not_found_image_url = (
    f"{config.site_url}{not_found_image}" if not_found_image else None
)

app.add_page(
    component=page_not_found,
    route="/404",
    title="YourBrand - Page Not Found",
    meta=get_page_meta_tags(
        "not_found", default_lang, "/404", image_url=full_not_found_image_url
    ),
    on_load=WebsiteState.sync_language,
)
