import reflex as rx

config = rx.Config(
    app_name="template_website",
    deploy_url="https://example.com",
    plugins=[
        rx.plugins.SitemapPlugin(),
    ],
    show_built_with_reflex=False,
)
