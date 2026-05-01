import os

def clear():
    os.system('cls' if os.name == 'nt' else 'clear')

def pause():
    input("\nPress Enter to continue...")

def print_table(headers, rows):
    col_widths = [max(len(str(h)), max((len(str(r[i])) for r in rows), default=0)) for i, h in enumerate(headers)]
    sep = "+-" + "-+-".join("-" * w for w in col_widths) + "-+"
    header_row = "| " + " | ".join(str(h).ljust(col_widths[i]) for i, h in enumerate(headers)) + " |"
    print(sep)
    print(header_row)
    print(sep)
    for row in rows:
        print("| " + " | ".join(str(row[i]).ljust(col_widths[i]) for i in range(len(headers))) + " |")
    print(sep)

def paginate_menu(current_page, total_count, limit=5, show_select=False):
    options = []
    if (current_page + 1) * limit < total_count:
        options.append("(N)ext Page")
    if current_page > 0:
        options.append("(P)revious Page")
    if show_select:
        options.append("(#) Select Item")
    options.append("(M)ain Menu")

    start = current_page * limit
    actual_showing = min(limit, total_count - start)
    total_pages = (total_count + limit - 1) // limit

    print(f"\nPage {current_page + 1} of {total_pages} | Showing {actual_showing} of {total_count} items")
    print("Options: " + " | ".join(options))
    return input("Selection: ").lower()