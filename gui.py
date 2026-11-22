 
import tkinter as tk
from tkinter import messagebox, filedialog

# Import AI/ML modules
from ai_engine.learning_needs_screening import assess_learning_needs
from ai_engine.adaptive_learning import ml_adaptive_learning
from ai_engine.analytics import calculate_learning_progress
from ai_engine.recommendation import recommend_activities
from ai_engine.simple_language import simplify_instruction
from ai_engine.multilingual_support import translate_instruction
from ai_engine.picture_to_phrase import (
    generate_phrase,
    PICTURE_PHRASES
)
from ai_engine.real_life_skills import assess_real_life_skills


# =========================================
# MAIN APPLICATION WINDOW
# =========================================

root = tk.Tk()
root.title("AI Learning Application")
root.geometry("1000x700")
root.configure(bg="#F2F6FC")
root.resizable(True, True)


# =========================================
# HEADER
# =========================================

header = tk.Frame(root, bg="#243B64", height=120)
header.pack(fill="x")

tk.Label(
    header,
    text="AI LEARNING APPLICATION",
    font=("Arial", 24, "bold"),
    fg="white",
    bg="#243B64"
).pack(pady=(25, 5))

tk.Label(
    header,
    text="Personalised Learning and Communication Support",
    font=("Arial", 12),
    fg="white",
    bg="#243B64"
).pack()


# =========================================
# WELCOME SECTION
# =========================================

welcome = tk.Label(
    root,
    text="Welcome! Choose a learning activity",
    font=("Arial", 18, "bold"),
    bg="#F2F6FC",
    fg="#243B64"
)
welcome.pack(pady=25)


# =========================================
# 1. LEARNING NEEDS SCREENING
# =========================================

def open_screening():

    window = tk.Toplevel(root)
    window.title("Learning Needs Screening")
    window.geometry("550x600")
    window.configure(bg="#F2F6FC")
    window.resizable(False, False)

    tk.Label(
        window,
        text="Learning Needs Screening",
        font=("Arial", 20, "bold"),
        bg="#F2F6FC",
        fg="#243B64"
    ).pack(pady=20)

    tk.Label(
        window,
        text="Enter student assessment scores (0-100)",
        font=("Arial", 11),
        bg="#F2F6FC",
        fg="#555555"
    ).pack(pady=5)

    skills = [
        "Reading",
        "Mathematics",
        "Memory",
        "Attention",
        "Communication"
    ]

    score_entries = {}

    for skill in skills:

        frame = tk.Frame(window, bg="#F2F6FC")
        frame.pack(pady=12)

        tk.Label(
            frame,
            text=skill,
            font=("Arial", 12, "bold"),
            width=16,
            anchor="w",
            bg="#F2F6FC",
            fg="#243B64"
        ).pack(side="left", padx=10)

        entry = tk.Entry(
            frame,
            font=("Arial", 12),
            width=15
        )
        entry.pack(side="left")

        score_entries[skill] = entry

    def evaluate():

        try:

            student_scores = {}

            for skill, entry in score_entries.items():

                value = entry.get().strip()

                if not value:
                    raise ValueError(
                        f"Please enter the {skill} score."
                    )

                score = float(value)

                if not 0 <= score <= 100:
                    raise ValueError(
                        f"{skill} score must be between 0 and 100."
                    )

                student_scores[skill] = score

            results = assess_learning_needs(student_scores)

            if not results:
                messagebox.showwarning(
                    "No Results",
                    "No screening results were generated.",
                    parent=window
                )
                return

            result_window = tk.Toplevel(window)
            result_window.title("Screening Results")
            result_window.geometry("650x650")
            result_window.configure(bg="#F2F6FC")

            tk.Label(
                result_window,
                text="Learning Screening Results",
                font=("Arial", 19, "bold"),
                bg="#F2F6FC",
                fg="#243B64"
            ).pack(pady=15)

            result_canvas = tk.Canvas(
                result_window,
                bg="#F2F6FC",
                highlightthickness=0
            )

            scrollbar = tk.Scrollbar(
                result_window,
                orient="vertical",
                command=result_canvas.yview
            )

            result_frame = tk.Frame(
                result_canvas,
                bg="#F2F6FC"
            )

            result_frame.bind(
                "<Configure>",
                lambda event: result_canvas.configure(
                    scrollregion=result_canvas.bbox("all")
                )
            )

            result_canvas.create_window(
                (0, 0),
                window=result_frame,
                anchor="nw",
                width=600
            )

            result_canvas.configure(
                yscrollcommand=scrollbar.set
            )

            result_canvas.pack(
                side="left",
                fill="both",
                expand=True,
                padx=(15, 0),
                pady=5
            )

            scrollbar.pack(
                side="right",
                fill="y",
                pady=5
            )

            for area, details in results.items():

                result_text = (
                    f"{area}\n"
                    f"Score: {details['score']}%\n"
                    f"Observation: {details['support']}\n"
                    f"Suggestion: {details['recommendation']}"
                )

                tk.Label(
                    result_frame,
                    text=result_text,
                    font=("Arial", 10),
                    bg="white",
                    fg="#243B64",
                    relief="groove",
                    width=65,
                    height=4,
                    justify="left",
                    anchor="w",
                    padx=12,
                    wraplength=550
                ).pack(pady=6, padx=10)

            tk.Label(
                result_frame,
                text=(
                    "These results provide educational guidance "
                    "and activity suggestions, not a medical "
                    "or disability diagnosis."
                ),
                font=("Arial", 9),
                bg="#F2F6FC",
                fg="#555555",
                wraplength=550
            ).pack(pady=15)

            tk.Button(
                result_frame,
                text="Close",
                command=result_window.destroy,
                bg="#243B64",
                fg="white",
                font=("Arial", 11, "bold"),
                width=15
            ).pack(pady=15)

        except ValueError as error:

            messagebox.showerror(
                "Invalid Input",
                str(error),
                parent=window
            )

        except Exception as error:

            messagebox.showerror(
                "Screening Error",
                f"Unable to complete screening:\n{error}",
                parent=window
            )

    tk.Button(
        window,
        text="Evaluate Learning Needs",
        font=("Arial", 12, "bold"),
        bg="#243B64",
        fg="white",
        activebackground="#DCE8F7",
        width=25,
        height=2,
        command=evaluate
    ).pack(pady=25)


# =========================================
# 2. ADAPTIVE LEARNING
# =========================================

def open_adaptive_learning():

    window = tk.Toplevel(root)
    window.title("Adaptive Learning")
    window.geometry("500x550")
    window.configure(bg="#F2F6FC")
    window.resizable(False, False)

    tk.Label(
        window,
        text="Adaptive Learning",
        font=("Arial", 20, "bold"),
        bg="#F2F6FC",
        fg="#243B64"
    ).pack(pady=20)

    tk.Label(
        window,
        text="Enter student learning performance",
        font=("Arial", 11),
        bg="#F2F6FC",
        fg="#555555"
    ).pack(pady=5)

    tk.Label(
        window,
        text="Correct Answers:",
        font=("Arial", 12),
        bg="#F2F6FC"
    ).pack(pady=(15, 5))

    correct_entry = tk.Entry(window, font=("Arial", 12))
    correct_entry.pack()

    tk.Label(
        window,
        text="Total Attempts:",
        font=("Arial", 12),
        bg="#F2F6FC"
    ).pack(pady=(15, 5))

    total_entry = tk.Entry(window, font=("Arial", 12))
    total_entry.pack()

    tk.Label(
        window,
        text="Current Difficulty:",
        font=("Arial", 12),
        bg="#F2F6FC"
    ).pack(pady=(15, 5))

    difficulty_var = tk.StringVar(value="easy")

    tk.OptionMenu(
        window,
        difficulty_var,
        "easy",
        "medium",
        "hard"
    ).pack()

    tk.Label(
        window,
        text="Completion Rate (0-100):",
        font=("Arial", 12),
        bg="#F2F6FC"
    ).pack(pady=(15, 5))

    completion_entry = tk.Entry(window, font=("Arial", 12))
    completion_entry.pack()

    def evaluate_adaptive_learning():

        try:

            correct = int(correct_entry.get().strip())
            total = int(total_entry.get().strip())
            completion = float(completion_entry.get().strip())

            if correct < 0 or total < 0:
                raise ValueError(
                    "Answers and attempts cannot be negative."
                )

            if total == 0:
                raise ValueError(
                    "Total attempts must be greater than zero."
                )

            if correct > total:
                raise ValueError(
                    "Correct answers cannot exceed total attempts."
                )

            if not 0 <= completion <= 100:
                raise ValueError(
                    "Completion rate must be between 0 and 100."
                )

            result = ml_adaptive_learning(
                correct_answers=correct,
                total_attempts=total,
                current_difficulty=difficulty_var.get(),
                completion_rate=completion
            )

            result_window = tk.Toplevel(window)
            result_window.title("Adaptive Learning Results")
            result_window.geometry("450x350")
            result_window.configure(bg="#F2F6FC")

            tk.Label(
                result_window,
                text="Adaptive Learning Results",
                font=("Arial", 18, "bold"),
                bg="#F2F6FC",
                fg="#243B64"
            ).pack(pady=20)

            result_text = (
                f"Accuracy: {result['accuracy']}%\n\n"
                f"Completion Rate: {result['completion_rate']}%\n\n"
                f"Current Difficulty: "
                f"{result['current_difficulty'].capitalize()}\n\n"
                f"Recommended Difficulty: "
                f"{result['recommended_difficulty']}"
            )

            tk.Label(
                result_window,
                text=result_text,
                font=("Arial", 12),
                bg="white",
                fg="#243B64",
                justify="left",
                padx=20,
                pady=20,
                relief="groove"
            ).pack(padx=20, pady=10)

            tk.Label(
                result_window,
                text=(
                    "Difficulty suggestions support learning "
                    "activities; they are not a diagnosis."
                ),
                font=("Arial", 9),
                bg="#F2F6FC",
                fg="#555555",
                wraplength=400
            ).pack(pady=10)

            tk.Button(
                result_window,
                text="Close",
                command=result_window.destroy,
                bg="#243B64",
                fg="white",
                width=15
            ).pack(pady=10)

        except ValueError as error:

            messagebox.showerror(
                "Invalid Input",
                str(error),
                parent=window
            )

        except Exception as error:

            messagebox.showerror(
                "Adaptive Learning Error",
                f"Unable to calculate recommendation:\n{error}",
                parent=window
            )

    tk.Button(
        window,
        text="Evaluate Performance",
        font=("Arial", 12, "bold"),
        bg="#243B64",
        fg="white",
        width=22,
        height=2,
        command=evaluate_adaptive_learning
    ).pack(pady=25)


# =========================================
# 3. LEARNING ANALYTICS
# =========================================

def open_learning_analytics():

    window = tk.Toplevel(root)
    window.title("Learning Analytics")
    window.geometry("550x650")
    window.configure(bg="#F2F6FC")
    window.resizable(False, False)

    tk.Label(
        window,
        text="Learning Analytics",
        font=("Arial", 20, "bold"),
        bg="#F2F6FC",
        fg="#243B64"
    ).pack(pady=20)

    tk.Label(
        window,
        text="Add student activity results",
        font=("Arial", 12),
        bg="#F2F6FC",
        fg="#555555"
    ).pack(pady=5)

    tk.Label(
        window,
        text="Select Learning Skill:",
        font=("Arial", 12),
        bg="#F2F6FC"
    ).pack(pady=(15, 5))

    skill_var = tk.StringVar(value="Reading")

    tk.OptionMenu(
        window,
        skill_var,
        "Reading",
        "Mathematics",
        "Memory",
        "Attention",
        "Communication"
    ).pack()

    tk.Label(
        window,
        text="Activity Result:",
        font=("Arial", 12),
        bg="#F2F6FC"
    ).pack(pady=(15, 5))

    answer_var = tk.StringVar(value="Correct")

    tk.OptionMenu(
        window,
        answer_var,
        "Correct",
        "Incorrect"
    ).pack()

    activity_attempts = []

    activity_list = tk.Listbox(
        window,
        width=55,
        height=8,
        font=("Arial", 10)
    )
    activity_list.pack(pady=15)

    def add_activity():

        attempt = {
            "skill": skill_var.get(),
            "correct": answer_var.get() == "Correct"
        }

        activity_attempts.append(attempt)

        status = (
            "Correct"
            if attempt["correct"]
            else "Incorrect"
        )

        activity_list.insert(
            tk.END,
            f"{attempt['skill']} - {status}"
        )

    tk.Button(
        window,
        text="Add Activity",
        font=("Arial", 11, "bold"),
        bg="#243B64",
        fg="white",
        width=18,
        command=add_activity
    ).pack(pady=5)

    def generate_analytics():

        try:

            if not activity_attempts:
                messagebox.showwarning(
                    "No Activities",
                    "Please add at least one activity.",
                    parent=window
                )
                return

            results = calculate_learning_progress(
                activity_attempts
            )

            result_window = tk.Toplevel(window)
            result_window.title("Learning Analytics Results")
            result_window.geometry("600x650")
            result_window.configure(bg="#F2F6FC")

            tk.Label(
                result_window,
                text="Learning Analytics Report",
                font=("Arial", 20, "bold"),
                bg="#F2F6FC",
                fg="#243B64"
            ).pack(pady=20)

            canvas = tk.Canvas(
                result_window,
                bg="#F2F6FC",
                highlightthickness=0
            )

            scrollbar = tk.Scrollbar(
                result_window,
                orient="vertical",
                command=canvas.yview
            )

            report_frame = tk.Frame(
                canvas,
                bg="#F2F6FC"
            )

            report_frame.bind(
                "<Configure>",
                lambda event: canvas.configure(
                    scrollregion=canvas.bbox("all")
                )
            )

            canvas.create_window(
                (0, 0),
                window=report_frame,
                anchor="nw",
                width=550
            )

            canvas.configure(
                yscrollcommand=scrollbar.set
            )

            canvas.pack(
                side="left",
                fill="both",
                expand=True,
                padx=(15, 0)
            )

            scrollbar.pack(
                side="right",
                fill="y"
            )

            summary = (
                f"Total Activities: {results['total_activities']}\n\n"
                f"Correct Answers: {results['correct_answers']}\n\n"
                f"Incorrect Answers: {results['incorrect_answers']}\n\n"
                f"Overall Accuracy: {results['accuracy']}%"
            )

            tk.Label(
                report_frame,
                text="Overall Performance",
                font=("Arial", 14, "bold"),
                bg="#F2F6FC",
                fg="#243B64"
            ).pack(pady=10)

            tk.Label(
                report_frame,
                text=summary,
                font=("Arial", 11),
                bg="white",
                fg="#243B64",
                justify="left",
                relief="groove",
                padx=20,
                pady=15
            ).pack(fill="x", padx=15)

            tk.Label(
                report_frame,
                text="Skill-wise Performance",
                font=("Arial", 14, "bold"),
                bg="#F2F6FC",
                fg="#243B64"
            ).pack(pady=15)

            for skill, data in results["skill_performance"].items():

                skill_text = (
                    f"Skill: {skill}\n"
                    f"Correct: {data['correct']}\n"
                    f"Total: {data['total']}\n"
                    f"Accuracy: {data['accuracy']}%"
                )

                tk.Label(
                    report_frame,
                    text=skill_text,
                    font=("Arial", 10),
                    bg="white",
                    fg="#243B64",
                    justify="left",
                    relief="groove",
                    padx=15,
                    pady=10
                ).pack(fill="x", padx=15, pady=5)

            practice = (
                ", ".join(results["areas_to_practice"])
                if results["areas_to_practice"]
                else "No specific areas identified."
            )

            tk.Label(
                report_frame,
                text="Areas to Practice",
                font=("Arial", 14, "bold"),
                bg="#F2F6FC",
                fg="#243B64"
            ).pack(pady=10)

            tk.Label(
                report_frame,
                text=practice,
                font=("Arial", 11),
                bg="white",
                fg="#243B64",
                wraplength=500,
                padx=15,
                pady=12
            ).pack(fill="x", padx=15)

            strong = (
                ", ".join(results["strong_areas"])
                if results["strong_areas"]
                else "Keep practising to build confidence."
            )

            tk.Label(
                report_frame,
                text="Strong Learning Areas",
                font=("Arial", 14, "bold"),
                bg="#F2F6FC",
                fg="#243B64"
            ).pack(pady=10)

            tk.Label(
                report_frame,
                text=strong,
                font=("Arial", 11),
                bg="white",
                fg="#243B64",
                wraplength=500,
                padx=15,
                pady=12
            ).pack(fill="x", padx=15)

            tk.Label(
                report_frame,
                text=(
                    "This report provides learning progress "
                    "information and practice suggestions."
                ),
                font=("Arial", 9),
                bg="#F2F6FC",
                fg="#555555",
                wraplength=500
            ).pack(pady=15)

            tk.Button(
                report_frame,
                text="Close",
                command=result_window.destroy,
                bg="#243B64",
                fg="white",
                width=15
            ).pack(pady=15)

        except Exception as error:

            messagebox.showerror(
                "Analytics Error",
                f"Unable to generate report:\n{error}",
                parent=window
            )

    tk.Button(
        window,
        text="Generate Analytics Report",
        font=("Arial", 12, "bold"),
        bg="#243B64",
        fg="white",
        width=25,
        height=2,
        command=generate_analytics
    ).pack(pady=15)


# =========================================
# 4. ACTIVITY RECOMMENDATION
# =========================================

def open_activity_recommendation():

    window = tk.Toplevel(root)
    window.title("Activity Recommendation")
    window.geometry("550x650")
    window.configure(bg="#F2F6FC")
    window.resizable(False, False)

    tk.Label(
        window,
        text="Activity Recommendation",
        font=("Arial", 20, "bold"),
        bg="#F2F6FC",
        fg="#243B64"
    ).pack(pady=20)

    tk.Label(
        window,
        text="Enter student performance for each skill (0-100)",
        font=("Arial", 11),
        bg="#F2F6FC",
        fg="#555555"
    ).pack(pady=5)

    skills = [
        "Reading",
        "Mathematics",
        "Memory",
        "Attention",
        "Communication"
    ]

    score_entries = {}

    for skill in skills:

        frame = tk.Frame(
            window,
            bg="#F2F6FC"
        )
        frame.pack(pady=10)

        tk.Label(
            frame,
            text=skill,
            font=("Arial", 12, "bold"),
            width=16,
            anchor="w",
            bg="#F2F6FC",
            fg="#243B64"
        ).pack(side="left", padx=10)

        entry = tk.Entry(
            frame,
            font=("Arial", 12),
            width=15
        )
        entry.pack(side="left")

        score_entries[skill] = entry

    # Generate activity recommendations
    def generate_recommendations():

        try:

            student_performance = {}

            for skill, entry in score_entries.items():

                value = entry.get().strip()

                if not value:
                    raise ValueError(
                        f"Please enter the {skill} score."
                    )

                accuracy = float(value)

                if not 0 <= accuracy <= 100:
                    raise ValueError(
                        f"{skill} score must be between 0 and 100."
                    )

                student_performance[skill] = accuracy

            # Call recommendation module
            recommendations = recommend_activities(
                student_performance
            )

            if not recommendations:
                messagebox.showwarning(
                    "No Recommendations",
                    "No activity recommendations were generated.",
                    parent=window
                )
                return

            # Results window
            result_window = tk.Toplevel(window)
            result_window.title("Recommended Activities")
            result_window.geometry("600x600")
            result_window.configure(bg="#F2F6FC")

            tk.Label(
                result_window,
                text="Recommended Learning Activities",
                font=("Arial", 19, "bold"),
                bg="#F2F6FC",
                fg="#243B64"
            ).pack(pady=20)

            # Scrollable results
            canvas = tk.Canvas(
                result_window,
                bg="#F2F6FC",
                highlightthickness=0
            )

            scrollbar = tk.Scrollbar(
                result_window,
                orient="vertical",
                command=canvas.yview
            )

            result_frame = tk.Frame(
                canvas,
                bg="#F2F6FC"
            )

            result_frame.bind(
                "<Configure>",
                lambda event: canvas.configure(
                    scrollregion=canvas.bbox("all")
                )
            )

            canvas.create_window(
                (0, 0),
                window=result_frame,
                anchor="nw",
                width=550
            )

            canvas.configure(
                yscrollcommand=scrollbar.set
            )

            canvas.pack(
                side="left",
                fill="both",
                expand=True,
                padx=(15, 0)
            )

            scrollbar.pack(
                side="right",
                fill="y"
            )

            # Display recommendations
            for item in recommendations:

                recommendation_text = (
                    f"Skill: {item['skill']}\n"
                    f"Activity: {item['activity']}\n"
                    f"Difficulty Level: {item['level']}\n"
                    f"Reason: {item['reason']}"
                )

                tk.Label(
                    result_frame,
                    text=recommendation_text,
                    font=("Arial", 11),
                    bg="white",
                    fg="#243B64",
                    justify="left",
                    anchor="w",
                    relief="groove",
                    padx=15,
                    pady=15,
                    wraplength=500
                ).pack(
                    fill="x",
                    padx=15,
                    pady=7
                )

            tk.Label(
                result_frame,
                text=(
                    "These activities are suggestions to support "
                    "learning and can be adjusted to the student's needs."
                ),
                font=("Arial", 9),
                bg="#F2F6FC",
                fg="#555555",
                wraplength=500
            ).pack(pady=15)

            tk.Button(
                result_frame,
                text="Close",
                command=result_window.destroy,
                bg="#243B64",
                fg="white",
                width=15
            ).pack(pady=15)

        except ValueError as error:

            messagebox.showerror(
                "Invalid Input",
                str(error),
                parent=window
            )

        except Exception as error:

            messagebox.showerror(
                "Recommendation Error",
                f"Unable to generate recommendations:\n{error}",
                parent=window
            )

    tk.Button(
        window,
        text="Generate Recommendations",
        font=("Arial", 12, "bold"),
        bg="#243B64",
        fg="white",
        width=25,
        height=2,
        command=generate_recommendations
    ).pack(pady=25)



# =========================================
# 5. SPEECH-TO-TEXT
# =========================================

def open_speech_to_text():

    window = tk.Toplevel(root)
    window.title("Speech-to-Text")
    window.geometry("650x550")
    window.configure(bg="#F2F6FC")
    window.resizable(True, True)

    tk.Label(
        window,
        text="Speech-to-Text",
        font=("Arial", 20, "bold"),
        bg="#F2F6FC",
        fg="#243B64"
    ).pack(pady=20)

    tk.Label(
        window,
        text="Choose an audio file and convert the speech into text.",
        font=("Arial", 11),
        bg="#F2F6FC",
        fg="#555555"
    ).pack(pady=5)

    audio_path_var = tk.StringVar(value="No audio file selected")

    def browse_audio():
        selected_file = filedialog.askopenfilename(
            parent=window,
            title="Select an audio file",
            filetypes=[
                ("Audio files", "*.wav *.mp3 *.m4a *.flac *.ogg *.wma"),
                ("All files", "*.*")
            ]
        )

        if selected_file:
            audio_path_var.set(selected_file)

    tk.Button(
        window,
        text="Browse Audio File",
        font=("Arial", 11, "bold"),
        bg="#243B64",
        fg="white",
        width=20,
        command=browse_audio
    ).pack(pady=15)

    tk.Label(
        window,
        textvariable=audio_path_var,
        font=("Arial", 9),
        bg="#F2F6FC",
        fg="#555555",
        wraplength=560
    ).pack(padx=20, pady=5)

    tk.Label(
        window,
        text="Recognized Text:",
        font=("Arial", 12, "bold"),
        bg="#F2F6FC",
        fg="#243B64"
    ).pack(anchor="w", padx=25, pady=(20, 5))

    output_frame = tk.Frame(window, bg="#F2F6FC")
    output_frame.pack(fill="both", expand=True, padx=25, pady=5)

    output_text = tk.Text(
        output_frame,
        height=10,
        wrap="word",
        font=("Arial", 11),
        relief="groove",
        padx=10,
        pady=10
    )
    output_scrollbar = tk.Scrollbar(
        output_frame,
        orient="vertical",
        command=output_text.yview
    )
    output_text.configure(yscrollcommand=output_scrollbar.set)

    output_scrollbar.pack(side="right", fill="y")
    output_text.pack(side="left", fill="both", expand=True)

    def transcribe_audio():

        audio_file = audio_path_var.get()

        if audio_file == "No audio file selected":
            messagebox.showwarning(
                "No Audio File",
                "Please browse and select an audio file first.",
                parent=window
            )
            return

        transcribe_button.config(state="disabled", text="Transcribing...")
        output_text.delete("1.0", tk.END)
        output_text.insert(
            tk.END,
            "Please wait. Speech recognition is running..."
        )
        window.update_idletasks()

        try:
            # Import here so the main application can open even if
            # Faster-Whisper has not yet been installed.
            from ai_engine.speech_to_text import convert_speech_to_text

            recognized_text = convert_speech_to_text(audio_file)

            output_text.delete("1.0", tk.END)

            if recognized_text.strip():
                output_text.insert(tk.END, recognized_text)
            else:
                output_text.insert(
                    tk.END,
                    "No speech was recognized in this audio file."
                )

        except Exception as error:
            output_text.delete("1.0", tk.END)
            messagebox.showerror(
                "Speech-to-Text Error",
                "Unable to transcribe the selected audio file.\n\n"
                f"Details: {error}\n\n"
                "Check that Faster-Whisper is installed and that "
                "the audio file is supported.",
                parent=window
            )

        finally:
            transcribe_button.config(
                state="normal",
                text="Transcribe Audio"
            )

    transcribe_button = tk.Button(
        window,
        text="Transcribe Audio",
        font=("Arial", 12, "bold"),
        bg="#243B64",
        fg="white",
        width=22,
        height=2,
        command=transcribe_audio
    )
    transcribe_button.pack(pady=20)



# =========================================
# 6. TEXT-TO-SPEECH
# =========================================

def open_text_to_speech():

    window = tk.Toplevel(root)
    window.title("Text-to-Speech")
    window.geometry("650x500")
    window.configure(bg="#F2F6FC")
    window.resizable(True, True)

    tk.Label(
        window,
        text="Text-to-Speech",
        font=("Arial", 20, "bold"),
        bg="#F2F6FC",
        fg="#243B64"
    ).pack(pady=20)

    tk.Label(
        window,
        text="Enter text below and click Speak Text to hear it.",
        font=("Arial", 11),
        bg="#F2F6FC",
        fg="#555555"
    ).pack(pady=5)

    tk.Label(
        window,
        text="Text to speak:",
        font=("Arial", 12, "bold"),
        bg="#F2F6FC",
        fg="#243B64"
    ).pack(anchor="w", padx=25, pady=(20, 5))

    text_frame = tk.Frame(window, bg="#F2F6FC")
    text_frame.pack(fill="both", expand=True, padx=25, pady=5)

    text_input = tk.Text(
        text_frame,
        height=10,
        wrap="word",
        font=("Arial", 12),
        relief="groove",
        padx=10,
        pady=10
    )

    text_scrollbar = tk.Scrollbar(
        text_frame,
        orient="vertical",
        command=text_input.yview
    )
    text_input.configure(yscrollcommand=text_scrollbar.set)

    text_scrollbar.pack(side="right", fill="y")
    text_input.pack(side="left", fill="both", expand=True)

    def speak_entered_text():

        text_to_speak = text_input.get("1.0", tk.END).strip()

        if not text_to_speak:
            messagebox.showwarning(
                "No Text",
                "Please enter some text before clicking Speak Text.",
                parent=window
            )
            return

        speak_button.config(state="disabled", text="Speaking...")
        window.update_idletasks()

        try:
            # Import here so the main application can open even if
            # pyttsx3 has not yet been installed.
            from ai_engine.text_to_speech import speak_text

            speak_text(text_to_speak)

        except Exception as error:
            messagebox.showerror(
                "Text-to-Speech Error",
                "Unable to convert the entered text into speech.\n\n"
                f"Details: {error}\n\n"
                "Check that pyttsx3 is installed and your system "
                "has a working speech engine.",
                parent=window
            )

        finally:
            speak_button.config(
                state="normal",
                text="Speak Text"
            )

    speak_button = tk.Button(
        window,
        text="Speak Text",
        font=("Arial", 12, "bold"),
        bg="#243B64",
        fg="white",
        width=22,
        height=2,
        command=speak_entered_text
    )
    speak_button.pack(pady=20)



# =========================================
# 7. SIMPLE LANGUAGE
# =========================================

def open_simple_language():

    window = tk.Toplevel(root)
    window.title("Simple Language")
    window.geometry("650x500")
    window.configure(bg="#F2F6FC")
    window.resizable(True, True)

    tk.Label(
        window,
        text="Simple Language",
        font=("Arial", 20, "bold"),
        bg="#F2F6FC",
        fg="#243B64"
    ).pack(pady=20)

    tk.Label(
        window,
        text="Enter a difficult instruction below.",
        font=("Arial", 11),
        bg="#F2F6FC",
        fg="#555555"
    ).pack(pady=5)

    tk.Label(
        window,
        text="Original Instruction:",
        font=("Arial", 12, "bold"),
        bg="#F2F6FC",
        fg="#243B64"
    ).pack(anchor="w", padx=25, pady=(20, 5))

    instruction_input = tk.Text(
        window,
        height=5,
        wrap="word",
        font=("Arial", 12),
        padx=10,
        pady=10
    )
    instruction_input.pack(fill="x", padx=25)

    tk.Label(
        window,
        text="Simple Instruction:",
        font=("Arial", 12, "bold"),
        bg="#F2F6FC",
        fg="#243B64"
    ).pack(anchor="w", padx=25, pady=(20, 5))

    result_label = tk.Label(
        window,
        text="The easy instruction will appear here.",
        font=("Arial", 12),
        bg="white",
        fg="#243B64",
        wraplength=550,
        justify="left",
        relief="groove",
        padx=15,
        pady=20
    )
    result_label.pack(fill="x", padx=25, pady=5)

    def simplify_text():

        instruction = instruction_input.get(
            "1.0", tk.END
        ).strip()

        if not instruction:
            messagebox.showwarning(
                "Empty Input",
                "Please enter an instruction.",
                parent=window
            )
            return

        simple_instruction = simplify_instruction(instruction)

        result_label.config(
            text=simple_instruction
        )

    tk.Button(
        window,
        text="Simplify Instruction",
        font=("Arial", 12, "bold"),
        bg="#243B64",
        fg="white",
        width=22,
        height=2,
        command=simplify_text
    ).pack(pady=20)



# =========================================
# 8. MULTILINGUAL SUPPORT
# =========================================

def open_multilingual_support():

    window = tk.Toplevel(root)
    window.title("Multilingual Support")
    window.geometry("600x450")

    tk.Label(
        window,
        text="Multilingual Support",
        font=("Arial", 20, "bold")
    ).pack(pady=20)

    tk.Label(window, text="Enter instruction:").pack()

    instruction_box = tk.Text(window, height=5, width=55)
    instruction_box.pack(pady=10)

    tk.Label(window, text="Select Language:").pack()

    language_var = tk.StringVar(value="English")

    languages = ["English", "Hindi", "Kannada", "Tamil", "Telugu"]

    language_menu = tk.OptionMenu(
        window, language_var, *languages
    )
    language_menu.pack(pady=10)

    result = tk.Label(
        window,
        text="Translation will appear here",
        wraplength=500,
        font=("Arial", 12)
    )
    result.pack(pady=20)

    def translate():
        instruction = instruction_box.get("1.0", tk.END).strip()

        if not instruction:
            messagebox.showwarning(
                "Warning", "Enter an instruction.",
                parent=window
            )
            return

        try:
            translated = translate_instruction(
                instruction, language_var.get()
            )
            result.config(text=str(translated))
        except Exception as e:
            messagebox.showerror(
                "Translation Error", str(e), parent=window
            )

    tk.Button(
        window,
        text="Translate",
        command=translate,
        bg="#243B64",
        fg="white"
    ).pack(pady=10)


# =========================================
# 9. PICTURE-TO-PHRASE
# =========================================


def open_picture_to_phrase():

    window = tk.Toplevel(root)
    window.title("Picture-to-Phrase")
    window.geometry("600x650")

    tk.Label(
        window,
        text="Picture-to-Phrase",
        font=("Arial", 20, "bold")
    ).pack(pady=15)

    tk.Label(
        window,
        text="Choose pictures to create a sentence:"
    ).pack(pady=5)

    pictures = list(PICTURE_PHRASES.keys())

    if not pictures:
        tk.Label(
            window,
            text="No pictures are currently available."
        ).pack(pady=10)
        return

    picture_vars = {}

    for picture in pictures:
        var = tk.BooleanVar()
        picture_vars[picture] = var

        tk.Checkbutton(
            window,
            text=str(picture),
            variable=var
        ).pack(anchor="w", padx=50)

    result = tk.Label(
        window,
        text="Your phrase will appear here.",
        font=("Arial", 14),
        wraplength=500,
        fg="#243B64"
    )

    def create_phrase():

        selected_pictures = [
            picture for picture, var in picture_vars.items()
            if var.get()
        ]

        if not selected_pictures:
            messagebox.showwarning(
                "Warning",
                "Select at least one picture.",
                parent=window
            )
            return

        try:
            phrase = generate_phrase(selected_pictures)
            result.config(text=str(phrase))

        except Exception as e:
            messagebox.showerror(
                "Error",
                str(e),
                parent=window
            )

    tk.Button(
        window,
        text="Generate Phrase",
        command=create_phrase,
        bg="#243B64",
        fg="white",
        font=("Arial", 11, "bold"),
        padx=15,
        pady=5
    ).pack(pady=15)

    result.pack(pady=15)

def open_real_life_skills():

    window = tk.Toplevel(root)
    window.title("Real-Life Skills Assessment")
    window.geometry("700x650")
    window.configure(bg="#F2F6FC")

    tk.Label(
        window,
        text="Real-Life Skills Assessment",
        font=("Arial", 20, "bold"),
        bg="#F2F6FC",
        fg="#243B64"
    ).pack(pady=20)

    questions = {
        "Money Management": "Which note has a value of 100 rupees?",
        "Time Recognition": "How many hours are there in one day?",
        "Shopping Skills": "A pencil costs 5 rupees. What is the cost of 2 pencils?",
        "Everyday Decision-Making": "What should you do before crossing a road?"
    }

    answer_entries = {}

    for skill, question in questions.items():

        frame = tk.Frame(window, bg="#F2F6FC")
        frame.pack(fill="x", padx=25, pady=10)

        tk.Label(
            frame,
            text=skill,
            font=("Arial", 12, "bold"),
            bg="#F2F6FC",
            fg="#243B64"
        ).pack(anchor="w")

        tk.Label(
            frame,
            text=question,
            font=("Arial", 11),
            bg="#F2F6FC",
            wraplength=600
        ).pack(anchor="w", pady=5)

        entry = tk.Entry(frame, font=("Arial", 12), width=45)
        entry.pack(anchor="w", pady=5)

        answer_entries[skill] = entry

    result_label = tk.Label(
        window,
        text="Your assessment results will appear here.",
        font=("Arial", 11),
        bg="white",
        fg="#243B64",
        wraplength=620,
        justify="left",
        padx=15,
        pady=15
    )
    result_label.pack(fill="x", padx=25, pady=15)

    def submit_assessment():

        student_answers = {
            skill: entry.get().strip()
            for skill, entry in answer_entries.items()
        }

        if any(not answer for answer in student_answers.values()):
            messagebox.showwarning(
                "Incomplete Answers",
                "Please answer all four questions.",
                parent=window
            )
            return

        try:
            assessment = assess_real_life_skills(student_answers)

            output = (
                f"Assessment Completed!\n\n"
                f"Total Questions: {assessment['total_questions']}\n"
                f"Correct Answers: {assessment['correct_answers']}\n"
                f"Incorrect Answers: {assessment['incorrect_answers']}\n"
                f"Final Score: {assessment['score']}%\n\n"
                f"DETAILED RESULTS\n\n"
            )

            for skill, details in assessment["results"].items():
                output += (
                    f"{skill}\n"
                    f"Your Answer: {details['your_answer']}\n"
                    f"Correct Answer: {details['correct_answer']}\n"
                    f"Result: {details['result']}\n"
                    f"Suggestion: {details['suggestion']}\n\n"
                )

            result_label.config(text=output)

        except Exception as e:
            messagebox.showerror(
                "Assessment Error",
                str(e),
                parent=window
            )

    tk.Button(
        window,
        text="Submit Assessment",
        font=("Arial", 12, "bold"),
        bg="#243B64",
        fg="white",
        width=25,
        height=2,
        command=submit_assessment
    ).pack(pady=10)






# =========================================
# MAIN BUTTON AREA
# =========================================

button_frame = tk.Frame(
    root,
    bg="#F2F6FC"
)
button_frame.pack(pady=10)

features = [
    "1. Learning Needs Screening",
    "2. Adaptive Learning",
    "3. Learning Analytics",
    "4. Activity Recommendation",
    "5. Speech-to-Text",
    "6. Text-to-Speech",
    "7. Simple Language",
    "8. Multilingual Support",
    "9. Picture-to-Phrase",
    "10. Real-Life Skills"
]


# =========================================
# FEATURE BUTTON FUNCTION
# =========================================

def open_feature(feature):

    if feature.startswith("1."):

        open_screening()

    elif feature.startswith("2."):

        open_adaptive_learning()

    elif feature.startswith("3."):

        open_learning_analytics()

    elif feature.startswith("4."):

        open_activity_recommendation()

    elif feature.startswith("5."):

        open_speech_to_text()

    elif feature.startswith("6."):

        open_text_to_speech()

    elif feature.startswith("7."):

       open_simple_language()

    elif feature.startswith("8."):
       open_multilingual_support()

    elif feature.startswith("9."):
      open_picture_to_phrase()

    elif feature.startswith("10."):
      open_real_life_skills()

    else:

        messagebox.showinfo(
            "Learning Feature",
            f"You selected:\n{feature}\n\n"
            "Feature integration is the next step."
        )


# =========================================
# CREATE FEATURE BUTTONS
# =========================================

for index, feature in enumerate(features):

    button = tk.Button(
        button_frame,
        text=feature,
        font=("Arial", 12, "bold"),
        bg="#FFFFFF",
        fg="#243B64",
        activebackground="#DCE8F7",
        width=32,
        height=2,
        relief="groove",
        command=lambda f=feature: open_feature(f)
    )

    button.grid(
        row=index // 2,
        column=index % 2,
        padx=15,
        pady=10
    )


# =========================================
# FOOTER
# =========================================

footer = tk.Label(
    root,
    text="AI Learning Application | Accessible Learning Support",
    font=("Arial", 10),
    bg="#F2F6FC",
    fg="#555555"
)
footer.pack(side="bottom", pady=15)


# =========================================
# EXIT BUTTON
# =========================================

exit_button = tk.Button(
    root,
    text="Exit Application",
    font=("Arial", 11, "bold"),
    bg="#C0392B",
    fg="white",
    width=18,
    command=root.destroy
)
exit_button.pack(pady=10)


# =========================================
# RUN APPLICATION
# =========================================

root.mainloop()
