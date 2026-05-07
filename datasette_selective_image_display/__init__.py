from datasette import hookimpl
from markupsafe import Markup, escape

ENDS = (".jpg", ".jpeg", ".png", ".gif", ".webp")

CELL_TEMPLATE = (
    '<div class="sid-cell">'
    '<img class="sid-image" src="{url}" width="200" loading="lazy">'
    '<a class="sid-url" href="{url}" target="_blank" rel="noopener">{url_text}</a>'
    '</div>'
)


@hookimpl
def render_cell(value, column, table, database, datasette):
    if not isinstance(value, str):
        return
    value = value.strip()
    if not value or " " in value:
        return
    if not (value.startswith("http://") or value.startswith("https://")):
        return
    if not any(value.lower().endswith(end) for end in ENDS):
        return

    plugin_config = datasette.plugin_config(
        "datasette-selective-image-display",
        database=database,
        table=table,
    )
    if plugin_config:
        allowed = plugin_config.get("columns")
        if allowed is not None and column not in allowed:
            return

    return Markup(CELL_TEMPLATE.format(
        url=escape(value),
        url_text=escape(value),
    ))


@hookimpl
def extra_css_urls():
    return ["/-/static-plugins/datasette_selective_image_display/styles.css"]


