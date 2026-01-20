import duckdb
from textual.app import App, ComposeResult
from textual.widgets import DataTable

CSV_FILE = "/Users/dev/Documents/projects/grain/sample_data/customers-100.csv"

result = duckdb.read_csv(CSV_FILE)


class TableApp(App):
    def compose(self) -> ComposeResult:
        yield DataTable()

    def on_mount(self) -> None:
        table = self.query_one(DataTable)

        columns = [d[0] for d in result.description]
        rows = result.fetchall()

        table.add_columns(*columns)
        table.add_rows(rows)


app = TableApp()
if __name__ == "__main__":
    app.run()
