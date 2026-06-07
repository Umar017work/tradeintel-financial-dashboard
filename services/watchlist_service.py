from services.database import get_db_connection
import sqlite3

class WatchlistService:
    """Service for managing the user's trading symbol watchlist."""

    def add_symbol(self, symbol):
        """Adds a symbol to the watchlist."""
        symbol = symbol.strip().upper()
        if not symbol:
            return {"success": False, "error": "Symbol cannot be empty"}
        
        try:
            conn = get_db_connection()
            cursor = conn.cursor()
            cursor.execute("INSERT INTO watchlist (symbol) VALUES (?)", (symbol,))
            conn.commit()
            conn.close()
            return {"success": True, "message": f"Symbol {symbol} added to watchlist"}
        except sqlite3.IntegrityError:
            return {"success": False, "error": f"Symbol {symbol} is already in watchlist"}
        except Exception as e:
            return {"success": False, "error": str(e)}

    def remove_symbol(self, symbol):
        """Removes a symbol from the watchlist."""
        symbol = symbol.strip().upper()
        try:
            conn = get_db_connection()
            cursor = conn.cursor()
            cursor.execute("DELETE FROM watchlist WHERE symbol = ?", (symbol,))
            changes = conn.total_changes
            conn.commit()
            conn.close()
            
            if changes > 0:
                return {"success": True, "message": f"Symbol {symbol} removed from watchlist"}
            else:
                return {"success": False, "error": f"Symbol {symbol} not found in watchlist"}
        except Exception as e:
            return {"success": False, "error": str(e)}

    def get_watchlist(self):
        """Returns the list of all watched symbols."""
        try:
            conn = get_db_connection()
            cursor = conn.cursor()
            cursor.execute("SELECT symbol FROM watchlist ORDER BY added_at DESC")
            rows = cursor.fetchall()
            conn.close()
            return {"success": True, "symbols": [row['symbol'] for row in rows]}
        except Exception as e:
            return {"success": False, "error": str(e)}
