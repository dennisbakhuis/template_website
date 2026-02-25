"""Translation strings for multi-language support."""

import reflex as rx

from .config import config
from .models import BlogPostDict


PAGE_TITLES = {
    "en": {
        "home": "YourBrand - Home",
        "about": "YourBrand - About",
        "blog": "YourBrand - Blog",
        "contact": "YourBrand - Contact",
        "not_found": "YourBrand - Page Not Found",
    },
    "nl": {
        "home": "YourBrand - Home",
        "about": "YourBrand - Over Ons",
        "blog": "YourBrand - Blog",
        "contact": "YourBrand - Contact",
        "not_found": "YourBrand - Pagina Niet Gevonden",
    },
}

PAGE_DESCRIPTIONS = {
    "en": {
        "home": "Welcome to YourBrand. We provide professional services tailored to your needs. Discover what we can do for you.",
        "about": "Learn more about YourBrand, our team, and our mission. We are dedicated to delivering excellence.",
        "blog": "Read our latest articles and insights. Stay up to date with industry trends and tips from our experts.",
        "contact": "Get in touch with YourBrand. We would love to hear from you. Send us a message and we will respond promptly.",
        "not_found": "The page you are looking for does not exist. Please return to the homepage.",
    },
    "nl": {
        "home": "Welkom bij YourBrand. Wij bieden professionele diensten op maat. Ontdek wat wij voor u kunnen doen.",
        "about": "Leer meer over YourBrand, ons team en onze missie. Wij zijn toegewijd aan het leveren van excellentie.",
        "blog": "Lees onze laatste artikelen en inzichten. Blijf op de hoogte van trends en tips van onze experts.",
        "contact": "Neem contact op met YourBrand. We horen graag van u. Stuur ons een bericht en we reageren snel.",
        "not_found": "De pagina die u zoekt bestaat niet. Ga terug naar de homepage.",
    },
}


PAGE_IMAGES = {
    "home": "/images/page_home/hero.svg",
    "about": "/images/page_about/hero.svg",
    "blog": "/images/page_blog/hero.svg",
    "contact": "/images/page_contact/hero.svg",
    "not_found": "/images/page_not_found/hero.svg",
}


LOCALE_MAP = {"en": "en_US", "nl": "nl_NL", "de": "de_DE"}


BREADCRUMB_NAMES = {
    "en": {
        "home": "Home",
        "about": "About",
        "blog": "Blog",
        "contact": "Contact",
    },
    "nl": {
        "home": "Home",
        "about": "Over Ons",
        "blog": "Blog",
        "contact": "Contact",
    },
}


ROUTE_MAPPINGS = {
    "en": {
        "home": "/en",
        "about": "/en/about",
        "contact": "/en/contact",
        "blog": "/en/blog",
    },
    "nl": {
        "home": "/nl",
        "about": "/nl/over-ons",
        "contact": "/nl/contact",
        "blog": "/nl/blog",
    },
}

PAGE_ROUTES = {
    "home": {"en": "/en", "nl": "/nl"},
    "about": {"en": "/en/about", "nl": "/nl/over-ons"},
    "blog": {"en": "/en/blog", "nl": "/nl/blog"},
    "contact": {"en": "/en/contact", "nl": "/nl/contact"},
}


def get_favicon_links() -> list[rx.Component]:
    return [
        rx.el.link(
            rel="icon",
            href="/favicon.svg",
            custom_attrs={"type": "image/svg+xml"},
        ),
    ]


def get_hreflang_tags(page_key: str) -> list:
    """Generate hreflang link tags for multi-language pages."""
    hreflang_tags: list[rx.Component] = []

    page_routes = PAGE_ROUTES.get(page_key, {})

    if not page_routes:
        return hreflang_tags

    for lang, route in page_routes.items():
        full_url = f"{config.site_url}{route}"
        hreflang_tags.append(
            rx.el.link(
                rel="alternate",
                href=full_url,
                custom_attrs={"hreflang": lang},
            )
        )

    default_lang = config.default_language
    if default_lang in page_routes:
        default_url = f"{config.site_url}{page_routes[default_lang]}"
        hreflang_tags.append(
            rx.el.link(
                rel="alternate",
                href=default_url,
                custom_attrs={"hreflang": "x-default"},
            )
        )

    return hreflang_tags


def get_blog_post_hreflang_tags(
    story_number: str, all_blog_posts: dict[str, list[BlogPostDict]]
) -> list:
    """Generate hreflang tags for blog posts based on story number."""
    hreflang_tags = []
    default_slug = None
    default_lang = config.default_language

    for lang, posts in all_blog_posts.items():
        for post in posts:
            if post.get("story_number") == story_number:
                slug = post["slug"]
                full_url = f"{config.site_url}/{lang}/blog/{slug}"
                hreflang_tags.append(
                    rx.el.link(
                        rel="alternate",
                        href=full_url,
                        custom_attrs={"hreflang": lang},
                    )
                )
                if lang == default_lang:
                    default_slug = slug
                break

    if default_slug:
        default_url = f"{config.site_url}/{default_lang}/blog/{default_slug}"
        hreflang_tags.append(
            rx.el.link(
                rel="alternate",
                href=default_url,
                custom_attrs={"hreflang": "x-default"},
            )
        )

    return hreflang_tags


def get_page_meta_tags(
    page_key: str,
    language: str,
    route: str,
    page_type: str = "website",
    image_url: str | None = None,
) -> list:
    """Generate complete meta tags for SEO including Open Graph and Twitter Cards."""
    title = PAGE_TITLES.get(language, {}).get(page_key, "YourBrand")
    description = PAGE_DESCRIPTIONS.get(language, {}).get(page_key, "")
    page_url = f"{config.site_url}{route}"
    locale = LOCALE_MAP.get(language, "en_US")

    meta_tags: list = [
        {"name": "description", "content": description},
        {"property": "og:title", "content": title},
        {"property": "og:description", "content": description},
        {"property": "og:url", "content": page_url},
        {"property": "og:type", "content": page_type},
        {"property": "og:locale", "content": locale},
        {"property": "og:site_name", "content": "YourBrand"},
        {"name": "twitter:card", "content": "summary_large_image"},
        {"name": "twitter:title", "content": title},
        {"name": "twitter:description", "content": description},
    ]

    if image_url:
        meta_tags.append({"name": "twitter:image", "content": image_url})

    meta_tags.append({"name": "apple-mobile-web-app-title", "content": "YourBrand"})

    meta_tags.append(
        rx.el.link(
            rel="canonical",
            href=page_url,
        )
    )

    hreflang_tags = get_hreflang_tags(page_key)
    meta_tags.extend(hreflang_tags)

    favicon_links = get_favicon_links()
    meta_tags.extend(favicon_links)

    return meta_tags


def get_blog_post_meta_tags(
    post_title: str,
    post_summary: str,
    language: str,
    route: str,
    story_number: str = "",
    all_blog_posts: dict[str, list[BlogPostDict]] = {},
    image_url: str | None = None,
) -> list:
    """Generate post-specific meta tags for individual blog posts."""
    full_title = f"{post_title} - YourBrand Blog"

    page_url = f"{config.site_url}{route}"
    locale = LOCALE_MAP.get(language, "en_US")

    meta_tags: list = [
        {"name": "description", "content": post_summary},
        {"property": "og:title", "content": full_title},
        {"property": "og:description", "content": post_summary},
        {"property": "og:url", "content": page_url},
        {"property": "og:type", "content": "article"},
        {"property": "og:locale", "content": locale},
        {"property": "og:site_name", "content": "YourBrand"},
        {"name": "twitter:card", "content": "summary_large_image"},
        {"name": "twitter:title", "content": full_title},
        {"name": "twitter:description", "content": post_summary},
    ]

    if image_url:
        meta_tags.append({"name": "twitter:image", "content": image_url})

    meta_tags.append({"name": "apple-mobile-web-app-title", "content": "YourBrand"})

    meta_tags.append(
        rx.el.link(
            rel="canonical",
            href=page_url,
        )
    )

    if story_number:
        hreflang_tags = get_blog_post_hreflang_tags(story_number, all_blog_posts)
        meta_tags.extend(hreflang_tags)

    favicon_links = get_favicon_links()
    meta_tags.extend(favicon_links)

    return meta_tags
