#!/usr/bin/env python3
"""
Math ITS - GUI Intelligent Tutoring System
Uses Owlready2 and Tkinter
"""

import tkinter as tk
from tkinter import messagebox, ttk

from owl_problem import load_new_problem


def setup_ui(self):
    # Menu bar
    menubar = tk.Menu(self.root)
    self.root.config(menu=menubar)

    file_menu = tk.Menu(menubar, tearoff=0)
    menubar.add_cascade(label='File', menu=file_menu)
    file_menu.add_command(label='Exit', command=self.root.quit)

    # Main container
    main_frame = ttk.Frame(self.root, padding='10')
    main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))

    # Configure grid weights
    self.root.columnconfigure(0, weight=1)
    self.root.rowconfigure(0, weight=1)
    main_frame.columnconfigure(0, weight=1)
    main_frame.rowconfigure(2, weight=1)

    # Header
    header_frame = ttk.Frame(main_frame)
    header_frame.grid(row=0, column=0, sticky=(tk.W, tk.E), pady=(0, 10))

    ttk.Label(
        header_frame,
        text='🎓 Math Intelligent Tutoring System',
        font=('Arial', 16, 'bold'),
    ).pack(side=tk.LEFT)

    self.score_label = ttk.Label(
        header_frame, text='Score: 0/0', font=('Arial', 12)
    )
    self.score_label.pack(side=tk.RIGHT)

    # Problem display frame
    problem_frame = ttk.LabelFrame(main_frame, text='Problem', padding='20')
    problem_frame.grid(row=1, column=0, sticky=(tk.W, tk.E), pady=(0, 10))
    problem_frame.columnconfigure(0, weight=1)

    type_select_frame = ttk.Frame(problem_frame)
    type_select_frame.grid(row=0, column=0, sticky=tk.W, pady=(0, 10))

    ttk.Label(
        type_select_frame,
        text='Select Problem Type:',
        font=(
            'Arial',
            10,
        ),
    ).pack(side=tk.LEFT, padx=(0, 10))

    self.problem_type_var = tk.StringVar(value='Any')

    for label in [
        'Any',
        'Addition',
        'Subtraction',
        'Multiplication',
        'Division',
    ]:
        ttk.Radiobutton(
            type_select_frame,
            text=label,
            value=label,
            variable=self.problem_type_var,
        ).pack(side=tk.LEFT)

    self.problem_id_label = ttk.Label(
        problem_frame, text='Load an ontology to start', font=('Arial', 10)
    )
    self.problem_id_label.grid(row=1, column=0, sticky=tk.W)

    self.difficulty_label = ttk.Label(
        problem_frame, text='', font=('Arial', 10)
    )
    self.difficulty_label.grid(row=2, column=0, sticky=tk.W)

    self.problem_label = ttk.Label(
        problem_frame, text='', font=('Arial', 24, 'bold')
    )
    self.problem_label.grid(row=3, column=0, pady=20)

    # Input frame
    input_frame = ttk.Frame(problem_frame)
    input_frame.grid(row=4, column=0, pady=10)

    ttk.Label(input_frame, text='Your Answer:', font=('Arial', 12)).pack(
        side=tk.LEFT, padx=(0, 10)
    )

    self.answer_entry = ttk.Entry(input_frame, font=('Arial', 14), width=15)
    self.answer_entry.pack(side=tk.LEFT, padx=(0, 10))
    self.answer_entry.bind('<Return>', lambda e: self.check_answer())

    self.submit_btn = ttk.Button(
        input_frame, text='Submit Answer', command=self.check_answer
    )
    self.submit_btn.pack(side=tk.LEFT)

    # Feedback and hints frame
    feedback_frame = ttk.Frame(main_frame)
    feedback_frame.grid(
        row=2, column=0, sticky=(tk.W, tk.E, tk.N, tk.S), pady=(0, 10)
    )
    feedback_frame.columnconfigure(0, weight=1)
    feedback_frame.rowconfigure(0, weight=1)

    # Feedback text with scrollbar
    feedback_scroll = ttk.Scrollbar(feedback_frame)
    feedback_scroll.grid(row=0, column=1, sticky=(tk.N, tk.S))

    self.feedback_text = tk.Text(
        feedback_frame,
        height=10,
        font=('Arial', 11),
        wrap=tk.WORD,
        yscrollcommand=feedback_scroll.set,
    )
    self.feedback_text.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
    feedback_scroll.config(command=self.feedback_text.yview)

    # Control buttons
    button_frame = ttk.Frame(main_frame)
    button_frame.grid(row=3, column=0, sticky=(tk.W, tk.E))

    ttk.Button(button_frame, text='Show Hint', command=self.show_hint).pack(
        side=tk.LEFT, padx=5
    )
    ttk.Button(
        button_frame, text='Show Solution', command=self.show_solution
    ).pack(side=tk.LEFT, padx=5)
    ttk.Button(
        button_frame,
        text='New Problem',
        command=lambda: load_new_problem(self),
    ).pack(side=tk.LEFT, padx=5)
    ttk.Button(
        button_frame, text='Reset Score', command=self.reset_score
    ).pack(side=tk.RIGHT, padx=5)
