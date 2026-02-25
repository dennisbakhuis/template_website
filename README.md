# Template Website

A multi-language website template built with [Reflex](https://reflex.dev/) (Python web framework). Supports English (primary) and Dutch out of the box, easily extensible to more languages.

## Features

- **Multi-language** support with configurable default language
- **Blog system** with markdown files and YAML frontmatter (optional, can be disabled)
- **Contact form** with email notifications and optional Turnstile bot protection
- **SEO** ready: Open Graph, Twitter Cards, hreflang tags, sitemap generation, structured data
- **Responsive design** with mobile-first breakpoint system
- **Theme system** with centralized colors, typography, spacing, and layout constants
- **Reusable components**: hero banners, cards, forms, responsive grids, and more

## Pages

| Page    | English Route | Dutch Route    |
|---------|--------------|----------------|
| Home    | `/en`        | `/nl`          |
| About   | `/en/about`  | `/nl/over-ons` |
| Blog    | `/en/blog`   | `/nl/blog`     |
| Contact | `/en/contact`| `/nl/contact`  |

## Quick Start

```bash
# Install dependencies
uv sync

# Start development server
uv run reflex run

# Compile only (check for errors)
uv run reflex compile
```

## Configuration

Copy `.env.example` to `.env` and configure:

```bash
cp .env.example .env
```

### Key settings

| Variable | Default | Description |
|----------|---------|-------------|
| `DEFAULT_LANGUAGE` | `en` | Default language for redirects |
| `SUPPORTED_LANGUAGES` | `["en", "nl"]` | Languages to register routes for |
| `BLOG_ENABLED` | `true` | Enable/disable blog routes and nav link |
| `SITE_URL` | `https://example.com` | Base URL for SEO tags |
| `SMTP_HOST` | `smtp.example.com` | SMTP server for contact form emails |
| `TURNSTILE_ENABLED` | `false` | Enable Cloudflare Turnstile bot protection |

## Customization

### Branding
1. Replace the logo SVG in `assets/images/shared/logo.svg`
2. Update "YourBrand" references in `template_website/translations.py`
3. Update colors in `template_website/theme.py`

### Adding a new page
1. Create a page module in `template_website/pages/`
2. Add route in `template_website/template_website.py`
3. Add translations in `template_website/translations.py`

### Adding a new language
1. Add the language code to `SUPPORTED_LANGUAGES` in `.env`
2. Add translations in `translations.py` and page section files
3. Create blog post translations (`.{lang}.md` files)

### Blog posts
Add markdown files to `template_website/data/blog_content/` with naming convention:
```
{number}_{slug}.{lang}.md
```
Example: `003_my-post.en.md`, `003_mijn-post.nl.md`

Each file needs YAML frontmatter:
```yaml
---
title: "Post Title"
slug: "post-slug"
summary: "Short description"
author: "Author Name"
date: "2025-01-15"
thumbnail: "thumbnail.svg"
thumbnail_alt: "Alt text"
tags: ["tag1", "tag2"]
category: "Category"
---
```

## Project Structure

```
template_website/
├── template_website.py      # App entry point, route registration
├── config.py                # Settings from .env
├── theme.py                 # Colors, fonts, spacing, layout
├── translations.py          # Page titles, descriptions, routes, SEO
├── components/              # Reusable UI components
├── pages/                   # Page modules with sections
│   ├── shared_sections/     # Header and footer
│   ├── home/
│   ├── about/
│   ├── blog/
│   ├── contact/
│   └── not_found/
├── states/                  # Reflex state classes
├── services/                # Blog, email, turnstile services
├── models/                  # Data models
└── data/blog_content/       # Markdown blog posts
```

## Tech Stack

- [Reflex](https://reflex.dev/) - Python web framework
- [Pydantic Settings](https://docs.pydantic.dev/latest/concepts/pydantic_settings/) - Configuration management
- [Mistletoe](https://github.com/miyuchina/mistletoe) - Markdown parsing
- [Font Awesome 4.7](https://fontawesome.com/v4/) - Icons
- [Lato](https://www.latofonts.com/) - Font family
