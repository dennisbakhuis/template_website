"""Theme settings and design system for the website.

Defines the complete design system including colors, typography,
spacing, and layout constants. All visual styling should reference these
constants to maintain consistency across the application.

Uses a blue/slate color palette with responsive font sizes and spacing
patterns for mobile-first design.
"""


class Colors:
    """Color palette for the brand and UI elements."""

    primary = {
        "50": "#f0f9ff",
        "100": "#dbeafe",
        "300": "#3b82f6",
        "500": "#2563eb",
        "700": "#1d4ed8",
    }

    backgrounds = {
        "white": "#ffffff",
        "accent_light": "#f0f4f8",
    }

    text = {
        "heading": "#111827",
        "subheading": "#1f2937",
        "content": "#1e293b",
        "white": "#ffffff",
        "muted": "#64748b",
        "placeholder": "#94a3b8",
        "secondary": "#475569",
        "link": "#2563eb",
    }

    borders = {
        "light": "#e2e8f0",
    }

    semantic = {
        "error": "#ef4444",
        "success": "#2563eb",
    }


class FontSizes:
    """Typography scale for responsive text sizing.

    All font sizes use rem units. Responsive sizes use 4-value arrays
    for breakpoints: [initial, sm, md, lg] = [0-639px, 640-767px, 768-1023px, 1024px+].
    """

    section_title = ["1.5rem", "1.75rem", "2rem", "2.25rem"]
    section_sub_title = ["1.25rem", "1.5rem", "1.75rem", "1.875rem"]
    regular = "1.125rem"
    button = "1.5rem"
    nav_link = "1.25rem"
    card_title = "1.25rem"
    body_accent = "1.25rem"
    small = ["1rem", "1.125rem", "1.375rem", "1.5rem"]

    hero_title = ["2.5rem", "4rem", "5rem", "6rem"]
    hero_subtitle = ["1.75rem", "2.25rem", "2.5rem", "2.7rem"]
    hero_cta_title = ["1.25rem", "1.375rem", "1.5rem", "1.625rem"]

    heading_h1 = ["1.375rem", "1.5rem", "1.75rem", "1.875rem"]
    heading_h2 = ["1.25rem", "1.375rem", "1.5rem", "1.625rem"]
    heading_h3 = ["1.125rem", "1.25rem", "1.375rem", "1.5rem"]
    heading_h4 = ["1rem", "1.125rem", "1.25rem", "1.375rem"]
    heading_h5 = ["1rem", "1.125rem", "1.25rem", "1.375rem"]
    heading_h6 = ["1rem", "1.125rem", "1.25rem", "1.375rem"]

    blog_heading_h1 = ["1.375rem", "1.5rem", "1.75rem", "1.875rem"]
    blog_heading_h2 = ["1.25rem", "1.375rem", "1.5rem", "1.625rem"]
    blog_heading_h3 = ["1.125rem", "1.25rem", "1.375rem", "1.5rem"]
    blog_heading_h4 = ["1rem", "1.125rem", "1.25rem", "1.375rem"]
    blog_heading_h5 = ["1rem", "1.125rem", "1.25rem", "1.375rem"]
    blog_heading_h6 = ["1rem", "1.125rem", "1.25rem", "1.375rem"]


class Spacing:
    """Spacing constants for consistent layout and rhythm."""

    container_padding = ["1rem", "1.5rem", "2rem", "2rem"]
    section_vertical = "5rem"

    responsive_2rem = ["0", "0", "0", "2rem"]
    responsive_2rem_left = ["0", "0", "0", "2rem"]
    responsive_2rem_right = ["0", "0", "0", "2rem"]

    hero_cta_padding = ["1rem", "1.5rem", "1.75rem", "2rem"]
    form_padding = ["1.5rem", "1.5rem", "2rem", "2.5rem"]

    grid_gap = "2rem"
    section_gap = "2rem"
    card_spacing = "3rem"

    image_margin_bottom = "2rem"
    text_margin_bottom = "1rem"
    button_margin_top = "1.5rem"

    blog_heading_margin_top = "2rem"
    blog_heading_margin_bottom = "1.5rem"
    blog_content_margin_bottom = "0.5rem"
    blog_image_margin = "2rem auto"
    blog_caption_margin_top = "0.5rem"


class Layout:
    """Layout constants for sizing, positioning, and responsive behavior."""

    image_max_width = "333px"
    image_border_radius = "4px"
    image_box_shadow = "0 4px 12px rgba(0, 0, 0, 0.15)"

    image_column_size = ["100%", "100%", "40%", "40%"]
    text_column_size = ["100%", "100%", "60%", "60%"]

    mobile_only = ["block", "block", "none", "none"]
    desktop_only = ["none", "none", "flex", "flex"]
    mobile_only_inline_flex = ["inline-flex", "inline-flex", "none", "none"]
    responsive_flex = ["block", "block", "flex", "flex"]

    hero_min_height = ["700px", "750px", "800px", "850px"]
    hero_cta_width = ["95%", "28rem", "32rem", "36rem"]
    hero_cta_max_width = ["95%", "90%", "85%", "38rem"]

    max_width = "1200px"
    card_max_width = "350px"
    card_min_width = "280px"

    blog_image_max_width = "800px"
    blog_image_border_radius = "8px"


class ImageDimensions:
    """Image dimension presets for preventing Cumulative Layout Shift."""

    hero_banner_home = {"width": "1920", "height": "1400"}
    hero_banner = {"width": "1200", "height": "900"}

    content_portrait = {"width": "486", "height": "800"}
    content_landscape = {"width": "666", "height": "500"}
    content_square = {"width": "1024", "height": "1024"}

    blog_thumbnail = {"width": "500", "height": "500"}
