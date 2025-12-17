#!/usr/bin/env python3
"""
Math ITS - GUI Intelligent Tutoring System
Uses Owlready2 and Tkinter
"""

import random
import tkinter as tk
from tkinter import messagebox

from owlready2 import get_ontology

from owl_gui import setup_ui
from owl_problem import load_new_problem


class MathITSGUI:
    def __init__(self, root):
        self.root = root
        self.root.title('Math ITS - Intelligent Tutoring System')
        self.root.geometry('800x600')
        self.root.resizable(True, True)

        self.onto = None
        self.current_problem = None
        self.current_details = None
        self.score = 0
        self.attempts = 0

        setup_ui(self)

    def load_ontology_on_start(self):
        try:
            self.onto = get_ontology(f'file://math_its.rdf').load()
            self.add_feedback(
                f'✓ Loaded ontology: {self.onto.base_iri}\n', 'success'
            )
            load_new_problem(self)
        except Exception as e:
            messagebox.showerror(
                'Error', f'Failed to load ontology: \n{str(e)}'
            )

    def check_answer(self):
        if not self.current_problem:
            return

        try:
            user_answer = int(self.answer_entry.get())
        except ValueError:
            messagebox.showwarning(
                'Invalid Input', 'Please enter a valid number!'
            )
            return

        self.attempts += 1
        correct = self.current_details['correct_answer']
        is_correct = user_answer == correct

        if is_correct:
            self.score += 1
            feedback = random.choice(
                [
                    "🎉 Excellent! That's correct!",
                    '✓ Perfect! You nailed it!',
                    '👏 Great job! You got it right!',
                    '⭐ Outstanding! Correct answer!',
                ]
            )
            self.add_feedback(feedback + '\n', 'success')
        else:
            diff = abs(user_answer - correct)
            if diff == 1:
                feedback = f'❌ So close! Off by 1. Answer is {correct}.'
            elif diff <= 5:
                feedback = f"❌ Not quite. You're close. Answer is {correct}."
            else:
                feedback = f'❌ Incorrect. The answer is {correct}.'
            self.add_feedback(feedback + '\n', 'error')

        self.update_score()

        if self.current_details['concepts']:
            concepts = ', '.join(self.current_details['concepts'])
            self.add_feedback(f'Concepts: {concepts}\n\n', 'info')

    def show_hint(self):
        if not self.current_problem:
            return

        d = self.current_details
        ptype = d.get('type', '')
        concepts = d.get('concepts', [])

        hints = {
            'Addition': 'Try adding column by column from the ones place.',
            'Subtraction': (
                'Borrow from the next column if top digit is smaller.'
            ),
            'Multiplication': 'Break it down: multiply each digit separately.',
            'Division': (
                'How many times does the divisor fit into the dividend?'
            ),
        }

        hint = hints.get(ptype, 'Think through step by step.')

        if 'carrying_concept' in concepts:
            hint += ' Watch for carrying!'
        if 'borrowing_concept' in concepts:
            hint += ' Remember to borrow!'
        if 'remainder_concept' in concepts:
            hint += ' There may be a remainder!'

        self.add_feedback(f'💡 Hint: {hint}\n\n', 'hint')

    def show_solution(self):
        if not self.current_problem:
            return

        steps = self.current_details.get('solution_steps', [])
        if steps:
            self.add_feedback('📚 Worked Solution:\n', 'info')
            for step in steps:
                self.add_feedback(
                    f"  Step {step['number']}: {step['description']}\n", 'info'
                )
            self.add_feedback('\n', 'info')
        else:
            self.add_feedback(
                'No solution steps available for this problem.\n\n', 'info'
            )

    def add_feedback(self, text, tag='normal'):
        self.feedback_text.insert(tk.END, text, tag)
        self.feedback_text.tag_config(
            'success', foreground='green', font=('Arial', 11, 'bold')
        )
        self.feedback_text.tag_config(
            'error', foreground='red', font=('Arial', 11, 'bold')
        )
        self.feedback_text.tag_config(
            'hint', foreground='blue', font=('Arial', 11, 'italic')
        )
        self.feedback_text.tag_config('info', foreground='dark gray')
        self.feedback_text.see(tk.END)

    def update_score(self):
        percentage = (
            (self.score / self.attempts * 100) if self.attempts > 0 else 0
        )
        self.score_label.config(
            text=f'Score: {self.score}/{self.attempts} ({percentage:.1f}%)'
        )

    def reset_score(self):
        if messagebox.askyesno(
            'Reset Score', 'Are you sure you want to reset your score?'
        ):
            self.score = 0
            self.attempts = 0
            self.update_score()
            self.feedback_text.delete(1.0, tk.END)
            self.add_feedback('Score reset. Good luck!\n\n', 'info')


def main():
    root = tk.Tk()
    app = MathITSGUI(root)
    app.load_ontology_on_start()
    root.mainloop()


if __name__ == '__main__':
    main()
