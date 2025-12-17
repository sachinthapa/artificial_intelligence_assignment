import random
import tkinter as tk
from tkinter import messagebox


def load_new_problem(self):
    problem_type = self.problem_type_var.get()
    if not self.onto:
        messagebox.showwarning('No Ontology', 'Please load an ontology first!')
        return

    problems = []

    if self.problem_type_var.get() == 'Any':
        for cls in [
            self.onto.Addition,
            self.onto.Subtraction,
            self.onto.Multiplication,
            self.onto.Division,
        ]:
            problems.extend(cls.instances())
    else:
        match problem_type:
            case 'Addition':
                problems.extend(self.onto.Addition.instances())
            case 'Subtraction':
                problems.extend(self.onto.Subtraction.instances())
            case 'Division':
                problems.extend(self.onto.Division.instances())
            case 'Multiplication':
                problems.extend(self.onto.Multiplication.instances())

    if not problems:
        messagebox.showerror('No Problems', 'No problems found in ontology!')
        return

    self.current_problem = random.choice(problems)
    self.current_details = get_problem_details(self, self.current_problem)
    display_problem(self)
    self.answer_entry.delete(0, tk.END)
    self.answer_entry.focus()


def get_problem_details(self, problem):
    details = {
        'id': getattr(problem, 'problemId', ['Unknown'])[0]
        if hasattr(problem, 'problemId')
        else 'Unknown',
        'operand1': problem.operand1[0] if hasattr(problem, 'operand1') else 0,
        'operand2': problem.operand2[0] if hasattr(problem, 'operand2') else 0,
        'difficulty': problem.hasDifficultyLevel[0]
        if hasattr(problem, 'hasDifficultyLevel')
        else 'Unknown',
    }

    if isinstance(problem, self.onto.Addition):
        details['type'] = 'Addition'
        details['operator'] = '+'
    elif isinstance(problem, self.onto.Subtraction):
        details['type'] = 'Subtraction'
        details['operator'] = '-'
    elif isinstance(problem, self.onto.Multiplication):
        details['type'] = 'Multiplication'
        details['operator'] = '×'
    elif isinstance(problem, self.onto.Division):
        details['type'] = 'Division'
        details['operator'] = '÷'

    if hasattr(problem, 'problemHasAnswer') and problem.problemHasAnswer:
        answer_node = problem.problemHasAnswer[0]
        if hasattr(answer_node, 'problemCorrectAnswer'):
            details['correct_answer'] = answer_node.problemCorrectAnswer[0]

    concepts = []
    if hasattr(problem, 'requiresUnderstandingOf'):
        concepts = [c.name for c in problem.requiresUnderstandingOf]
    details['concepts'] = concepts

    details['solution_steps'] = []
    if hasattr(problem, 'problemHasSolution') and problem.problemHasSolution:
        solution = problem.problemHasSolution[0]
        if hasattr(solution, 'solutionHasStep'):
            steps = []
            for step in solution.solutionHasStep:
                step_num = step.step[0] if hasattr(step, 'step') else 0
                step_desc = (
                    step.stepDescription[0]
                    if hasattr(step, 'stepDescription')
                    else ''
                )
                steps.append(
                    {
                        'number': step_num,
                        'description': step_desc.strip('"'),
                    }
                )
            details['solution_steps'] = sorted(
                steps, key=lambda x: x['number']
            )

    return details


def display_problem(self):
    d = self.current_details
    self.problem_id_label.config(
        text=f"Problem ID: {d['id']} | Type: {d['type']}"
    )
    self.difficulty_label.config(text=f"Difficulty: {d['difficulty']}")
    self.problem_label.config(
        text=f"{d['operand1']} {d['operator']} {d['operand2']} = ?"
    )
