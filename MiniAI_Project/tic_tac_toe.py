import tkinter as tk
from tkinter import messagebox
import random

class TicTacToeGUI:
    def __init__(self, root):
        """Initialize the Tic-Tac-Toe game GUI."""
        self.root = root
        self.root.title("AI Tic-Tac-Toe")
        self.root.configure(bg='#111827') # Corresponds to bg-gray-900

        # Game constants
        self.PLAYER = 'X'
        self.AI = 'O'

        # --- UI Elements ---
        
        # Title Label
        self.title_label = tk.Label(
            self.root, 
            text="AI Tic-Tac-Toe", 
            font=('Inter', 28, 'bold'), 
            fg='#34D399', # A mix of emerald and sky
            bg='#111827'
        )
        self.title_label.pack(pady=(20, 10))

        # Status Label
        self.status_label = tk.Label(
            self.root, 
            text=f"Your turn ({self.PLAYER})", 
            font=('Inter', 14), 
            fg='#9CA3AF', # gray-400
            bg='#111827'
        )
        self.status_label.pack(pady=(0, 20))

        # Frame for the board
        self.board_frame = tk.Frame(self.root, bg='#1F2937') # gray-800
        self.board_frame.pack(padx=20, pady=10)

        # Create board buttons
        self.buttons = []
        for i in range(9):
            button = tk.Button(
                self.board_frame, 
                text='', 
                font=('Inter', 24, 'bold'), 
                width=5, 
                height=2,
                bg='#374151', # gray-700
                fg='white',
                relief='flat',
                activebackground='#4B5563', # gray-600
                command=lambda i=i: self.handle_cell_click(i)
            )
            row, col = divmod(i, 3)
            button.grid(row=row, column=col, padx=5, pady=5)
            self.buttons.append(button)

        # Restart Button
        self.restart_button = tk.Button(
            self.root, 
            text="Restart Game", 
            font=('Inter', 12, 'bold'), 
            bg='#10B981', # emerald-500
            fg='white',
            relief='flat',
            activebackground='#059669', # emerald-600
            padx=20,
            pady=10,
            command=self.initialize_game
        )
        self.restart_button.pack(pady=20)
        
        # Initialize game state
        self.initialize_game()

    def initialize_game(self):
        """Resets the game to its initial state."""
        self.board_state = [''] * 9
        self.current_player = self.PLAYER
        self.game_active = True
        self.status_label.config(text=f"Your turn ({self.PLAYER})")
        for i in range(9):
            self.buttons[i].config(
                text='', 
                state=tk.NORMAL, 
                bg='#374151' # gray-700
            )

    def handle_cell_click(self, index):
        """Handles a click on a cell by the player."""
        if self.board_state[index] == '' and self.game_active and self.current_player == self.PLAYER:
            self.make_move(index, self.PLAYER)
            if self.game_active:
                self.current_player = self.AI
                self.status_label.config(text=f"AI's turn ({self.AI})")
                # Add a delay for the AI move to feel more natural
                self.root.after(500, self.ai_move)

    def make_move(self, index, player):
        """Makes a move on the board for the given player."""
        if self.board_state[index] == '' and self.game_active:
            self.board_state[index] = player
            self.buttons[index].config(text=player, state=tk.DISABLED)
            if player == self.PLAYER:
                self.buttons[index].config(disabledforeground='#34D399') # emerald-400
            else:
                self.buttons[index].config(disabledforeground='#F87171') # red-400

            if self.check_win(self.board_state, player):
                self.end_game(False, player)
            elif self.is_draw(self.board_state):
                self.end_game(True)

    def check_win(self, board, player):
        """Checks if a player has won the game."""
        winning_combos = [
            [0, 1, 2], [3, 4, 5], [6, 7, 8],  # Rows
            [0, 3, 6], [1, 4, 7], [2, 5, 8],  # Columns
            [0, 4, 8], [2, 4, 6]              # Diagonals
        ]
        for combo in winning_combos:
            if all(board[i] == player for i in combo):
                return True
        return False
        
    def get_winning_combo(self, board, player):
        winning_combos = [
            [0, 1, 2], [3, 4, 5], [6, 7, 8],
            [0, 3, 6], [1, 4, 7], [2, 5, 8],
            [0, 4, 8], [2, 4, 6]
        ]
        for combo in winning_combos:
            if all(board[i] == player for i in combo):
                return combo
        return None

    def is_draw(self, board):
        """Checks if the game is a draw."""
        return '' not in board

    def end_game(self, draw, winner=None):
        """Ends the game and shows the result."""
        self.game_active = False
        for button in self.buttons:
            button.config(state=tk.DISABLED)

        if draw:
            self.status_label.config(text="It's a Draw!")
            messagebox.showinfo("Game Over", "It's a Draw! A well-fought battle.")
        else:
            self.status_label.config(text=f"{winner} wins!")
            self.highlight_winning_cells(winner)
            if winner == self.PLAYER:
                 messagebox.showinfo("Congratulations!", "You defeated the AI!")
            else:
                 messagebox.showinfo("Game Over", "The AI has won this round.")

    def highlight_winning_cells(self, winner):
        combo = self.get_winning_combo(self.board_state, winner)
        if combo:
            for index in combo:
                self.buttons[index].config(bg='#10B981') # emerald-500

    # --- AI Logic (Minimax Algorithm) ---
    
    def ai_move(self):
        """Calculates and performs the AI's move."""
        if not self.game_active:
            return
            
        best_move = self.find_best_move(self.board_state)
        self.make_move(best_move['index'], self.AI)

        if self.game_active:
            self.current_player = self.PLAYER
            self.status_label.config(text=f"Your turn ({self.PLAYER})")

    def find_best_move(self, board):
        """Finds the best move for the AI using the minimax algorithm."""
        return self.minimax(board, self.AI)
    
    def minimax(self, new_board, player):
        """Minimax algorithm implementation."""
        available_spots = [i for i, spot in enumerate(new_board) if spot == '']

        # Base cases: check for terminal states
        if self.check_win(new_board, self.PLAYER):
            return {'score': -10}
        elif self.check_win(new_board, self.AI):
            return {'score': 10}
        elif not available_spots:
            return {'score': 0}
        
        moves = []
        for i in available_spots:
            move = {'index': i}
            new_board[i] = player

            if player == self.AI:
                result = self.minimax(new_board, self.PLAYER)
                move['score'] = result['score']
            else:
                result = self.minimax(new_board, self.AI)
                move['score'] = result['score']
            
            # Reset the spot to empty
            new_board[i] = ''
            moves.append(move)

        if player == self.AI:
            best_score = -10000
            best_move = None
            for move in moves:
                if move['score'] > best_score:
                    best_score = move['score']
                    best_move = move
        else:
            best_score = 10000
            best_move = None
            for move in moves:
                if move['score'] < best_score:
                    best_score = move['score']
                    best_move = move
        
        return best_move

if __name__ == "__main__":
    root = tk.Tk()
    game = TicTacToeGUI(root)
    root.mainloop()
