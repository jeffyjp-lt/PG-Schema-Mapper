# schema_mapper.py
import psycopg2
import json
from config import DB_CONFIG

def get_connection():
    return psycopg2.connect(**DB_CONFIG)

def fetch_columns(table_list):
    query = """
    SELECT table_name, column_name, data_type
    FROM information_schema.columns
    WHERE table_schema = 'public' AND table_name = ANY(%s)
    ORDER BY table_name, ordinal_position;
    """
    with get_connection() as conn, conn.cursor() as cur:
        cur.execute(query, (table_list,))
        return cur.fetchall()

def fetch_foreign_keys(table_list):
    query = """
    SELECT
        tc.table_schema,
        tc.table_name AS source_table,
        kcu.column_name AS source_column,
        ccu.table_name AS target_table,
        ccu.column_name AS target_column
    FROM information_schema.table_constraints AS tc
    JOIN information_schema.key_column_usage AS kcu
        ON tc.constraint_name = kcu.constraint_name
        AND tc.table_schema = kcu.table_schema
    JOIN information_schema.constraint_column_usage AS ccu
        ON ccu.constraint_name = tc.constraint_name
        AND ccu.table_schema = tc.table_schema
    WHERE tc.constraint_type = 'FOREIGN KEY'
      AND tc.table_schema = 'public'
      AND (tc.table_name = ANY(%s) OR ccu.table_name = ANY(%s))
    ORDER BY source_table;
    """
    with get_connection() as conn, conn.cursor() as cur:
        cur.execute(query, (table_list, table_list))
        return cur.fetchall()

def generate_mapping(tables, out_format="text"):
    cols = fetch_columns(tables)
    fks = fetch_foreign_keys(tables)

    # build structure
    tables_dict = {}
    for tbl, col, dtype in cols:
        tables_dict.setdefault(tbl, []).append({"column": col, "type": dtype})

    fk_list = []
    for schema, src_tbl, src_col, tgt_tbl, tgt_col in fks:
        fk_list.append({
            "source_table": src_tbl,
            "source_column": src_col,
            "target_table": tgt_tbl,
            "target_column": tgt_col
        })

    if out_format == "json":
        out = {"tables": tables_dict, "foreign_keys": fk_list}
        return json.dumps(out, indent=2)
    else:
        # human readable text
        lines = []
        lines.append("Tables and Columns:")
        for tbl, cols in tables_dict.items():
            col_str = ", ".join(f"{c['column']} ({c['type']})" for c in cols)
            lines.append(f"  {tbl}: {col_str}")
        lines.append("\nForeign Key Relationships:")
        for fk in fk_list:
            lines.append(f"  {fk['source_table']}.{fk['source_column']} → {fk['target_table']}.{fk['target_column']}")
        return "\n".join(lines)
