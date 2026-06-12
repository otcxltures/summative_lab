from rich.console import Console
from rich.table import Table


def pretty_print(items, title: str = "Items"):
    console = Console()
    if not items:
        console.print(f"[bold]{title}[/bold]: (none)")
        return
    # derive columns from keys of first item
    keys = []
    for it in items:
        for k in it.keys():
            if k not in keys:
                keys.append(k)
    table = Table(title=title)
    for k in keys:
        table.add_column(k)
    for it in items:
        row = [str(it.get(k, "")) for k in keys]
        table.add_row(*row)
    console.print(table)
