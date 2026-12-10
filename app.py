

import gradio as gr
import html


# ============================================================
# SCHOLARSORT | CISC 121 FINAL PROJECT
# Created by Sanya Shah | 20621675
# ============================================================


# ============================================================
# 1. SCORING SYSTEM
# ============================================================

# Calculate each applicant's weighted score out of 100.
def calculate_score(gpa, hours, essay):
    # Convert each category into its assigned portion of the final score.
    gpa_points = (float(gpa) / 4.3) * 40
    volunteer_points = (min(float(hours), 100) / 100) * 20
    essay_points = (float(essay) / 100) * 40

    return round(gpa_points + volunteer_points + essay_points, 2)


# Validate the form entries and package them into one applicant record.
def create_applicant(name, gpa, hours, essay):
    # Remove extra spaces from the applicant's name.
    name = str(name or "").strip()

    if not name:
        raise ValueError("Enter an applicant name.")

    if gpa is None or str(gpa).strip() == "":
        raise ValueError("Enter a GPA (0–4.3).")
    if hours is None or str(hours).strip() == "":
        raise ValueError("Enter volunteer hours.")
    if essay is None or str(essay).strip() == "":
        raise ValueError("Enter an essay score (0–100).")

    if not 0 <= float(gpa) <= 4.3:
        raise ValueError("GPA must be between 0 and 4.3.")

    if float(hours) < 0:
        raise ValueError("Volunteer hours cannot be negative.")

    if not 0 <= float(essay) <= 100:
        raise ValueError("Essay score must be between 0 and 100.")

    return {
        "name": name,
        "gpa": round(float(gpa), 2),
        "hours": int(float(hours)),
        "essay": round(float(essay), 2),
        "score": calculate_score(gpa, hours, essay)
    }


# ============================================================
# 2. MERGE SORT ALGORITHM
# ============================================================

def merge_sort(applicants):
    # BASE CASE: A list with zero or one applicant is already sorted.
    if len(applicants) <= 1:
        return applicants[:]

    # DIVIDE: Split the current list into two smaller sublists.
    middle = len(applicants) // 2
    left_half = applicants[:middle]
    right_half = applicants[middle:]

    # CONQUER: Recursively sort each half before combining them.
    left = merge_sort(left_half)
    right = merge_sort(right_half)

    # MERGE: Compare the first remaining applicant in each half.
    # The applicant with the higher score is placed into the result first.
    merged = []
    left_index = 0
    right_index = 0

    while left_index < len(left) and right_index < len(right):
        if left[left_index]["score"] >= right[right_index]["score"]:
            merged.append(left[left_index])
            left_index += 1
        else:
            merged.append(right[right_index])
            right_index += 1

    # APPEND REMAINING ITEMS: The leftover half is already in sorted order.
    merged.extend(left[left_index:])
    merged.extend(right[right_index:])

    # RETURN: Give the fully merged, descending list back to the caller.
    return merged


# ============================================================
# 3. STARTER APPLICANTS
# ============================================================

# Sample records shown when the application first opens.
STARTER = [
    create_applicant("Ava Patel", 4.1, 85, 92),
    create_applicant("Noah Chen", 3.8, 100, 88),
    create_applicant("Mia Thompson", 4.3, 65, 95),
    create_applicant("Ethan Singh", 3.9, 95, 84),
    create_applicant("Olivia Martin", 4.0, 75, 90),
    create_applicant("Lucas Brown", 3.6, 100, 91)
]


# Convert applicant dictionaries into rows for the database table.
def display_table(data):
    return [
        [a["name"], a["gpa"], a["hours"], a["essay"], a["score"]]
        for a in data
    ]


# ============================================================
# 4. SCHOLARSHIP RANKING
# ============================================================

# Create the ranked applicant cards and mark the selected shortlist.
def display_ranking(data, top_n):
    # Handle an empty database before building the ranking display.
    if not data:
        return "<p class='empty-note'>No applicants available.</p>"

    top_n = max(1, int(top_n or 1))
    pieces = ["<div class='ranking-list'>"]

    for i, applicant in enumerate(data):
        shortlisted = i < top_n
        status = "SHORTLISTED" if shortlisted else "NOT SHORTLISTED"
        css_class = "shortlisted" if shortlisted else "not-shortlisted"

        pieces.append(f"""
        <div class="rank-card {css_class}">
            <div class="rank-info">
                <strong>#{i + 1} {html.escape(applicant['name'])}</strong>
                <span>
                    GPA: {applicant['gpa']}/4.3 |
                    Volunteer hours: {applicant['hours']} |
                    Essay: {applicant['essay']}
                </span>
                <small>{status}</small>
            </div>
            <strong class="rank-score">
                {applicant['score']:.2f}/100
            </strong>
        </div>
        """)

    pieces.append("</div>")
    return "".join(pieces)


# ============================================================
# 5. LIVE MERGE SORT VISUALIZATION
# ============================================================

# Build the live recursive split-and-merge tree for the current applicants.
def visualize_merge_sort(applicants):
    # Do not draw a tree when there are no applicant records.
    if not applicants:
        return "<p>Add applicants first.</p>"

    stages = {}

    # Recursively build the split tree and return each sorted sublist.
    def build(items):
        # A one-applicant sublist is the base case of the recursion.
        if len(items) == 1:
            return {
                "items": items[:],
                "left": None,
                "right": None
            }, items[:]

        middle = len(items) // 2

        left_node, left_sorted = build(items[:middle])
        right_node, right_sorted = build(items[middle:])

        merged = []
        i = j = 0

        while i < len(left_sorted) and j < len(right_sorted):
            if left_sorted[i]["score"] >= right_sorted[j]["score"]:
                merged.append(left_sorted[i])
                i += 1
            else:
                merged.append(right_sorted[j])
                j += 1

        merged.extend(left_sorted[i:])
        merged.extend(right_sorted[j:])

        stages.setdefault(len(merged), []).append(merged[:])

        return {
            "items": items[:],
            "left": left_node,
            "right": right_node
        }, merged

    tree, final_sorted = build(applicants)

    # Reusable HTML card for one applicant and their calculated score.
    def person_card(applicant, extra=""):
        return f"""
        <div class="person {extra}">
            <b>{html.escape(applicant['name'])}</b>
            <span>{applicant['score']:.2f} points</span>
        </div>
        """

    # Display a group of applicants at one stage of the algorithm.
    def group_card(items, label, kind="split-group"):
        people = "".join(person_card(a) for a in items)

        return f"""
        <div class="group-card {kind}">
            <div class="group-label">{label}</div>
            <div class="people-grid">{people}</div>
        </div>
        """

    # Turn each recursive node into a visual card with its child branches.
    def render_node(node, root=False):
        if root:
            label = "ORIGINAL APPLICANT LIST"
        elif len(node["items"]) == 1:
            label = "SINGLE ELEMENT"
        else:
            label = "DIVIDED SUBLIST"

        card = group_card(
            node["items"],
            label,
            "original-group" if root else "split-group"
        )

        if node["left"] is None:
            return f"""
            <div class="tree-node leaf">{card}</div>
            """

        children = (
            render_node(node["left"]) +
            render_node(node["right"])
        )

        return f"""
        <div class="tree-node">
            {card}
            <div class="tree-children">{children}</div>
        </div>
        """

    tree_html = render_node(tree, True)

    stage_html = []

    for level in stages:
        cards = "".join(
            group_card(group, f"SORTED GROUP {i + 1}", "merge-group")
            for i, group in enumerate(stages[level])
        )

        stage_html.append(f"""
        <section class="merge-stage">
            <h4>MERGE STAGE</h4>
            <div class="merge-groups">{cards}</div>
        </section>
        """)

    final_cards = "".join(
        person_card(a, "final-person")
        for a in final_sorted
    )

    return f"""
    <div class="ms-wrap">
        <h3 class="ms-title">MERGE SORT — DIVIDE AND CONQUER</h3>
        <p class="ms-subtitle">
            Follow the recursive divisions and merges of the applicants.
        </p>

        <div class="ms-heading">RECURSIVE DIVISIONS</div>

        <div class="tree-scroll">
            <div class="tree-root">{tree_html}</div>
        </div>

        <div class="ms-heading">MERGING SORTED GROUPS</div>
        {''.join(stage_html)}

        <div class="final-block">
            <h4>FINAL SORTED LIST · HIGHEST TO LOWEST</h4>
            <div class="final-list">{final_cards}</div>
        </div>
    </div>
    """



# ============================================================
# 6. MERGE SORT EXPLANATION + COMPACT VISUAL WALKTHROUGH
# ============================================================

def merge_sort_explanation():
    # A short teaching example, separate from the live applicant ranking.
    # Values are sorted from highest to lowest, just like ScholarSort.
    return """
    <section class="merge-learning">
        <div class="learning-heading">
            <span class="learning-kicker">THE ALGORITHM BEHIND SCHOLARSORT</span>
            <h2>HOW MERGE SORT WORKS</h2>
            <p>Merge Sort uses <strong>divide and conquer</strong>: split the list, sort the small parts, then merge them in order.</p>
        </div>

        <div class="learning-steps">
            <div class="learning-step">
                <span class="step-number">01</span>
                <strong>DIVIDE</strong>
                <p>Keep splitting the list into halves.</p>
            </div>
            <div class="learning-step">
                <span class="step-number">02</span>
                <strong>BASE CASE</strong>
                <p>One value per group means each group is sorted.</p>
            </div>
            <div class="learning-step">
                <span class="step-number">03</span>
                <strong>MERGE</strong>
                <p>Compare the first values. Move the larger one into the result.</p>
            </div>
        </div>

        <div class="walkthrough">
            <div class="walkthrough-top">
                <div>
                    <span class="learning-kicker">QUICK WALKTHROUGH</span>
                    <h3>Sort six mixed values</h3>
                </div>
                <span class="order-pill">HIGHEST → LOWEST</span>
            </div>

            <div class="walk-section-label">1. START</div>
            <div class="number-group original">
                <span>38</span><span>12</span><span>27</span><span>43</span><span>9</span><span>31</span>
            </div>

            <div class="walk-arrow">↓ <span>Split into halves, then into single values</span></div>
            <div class="split-grid">
                <div class="split-panel"><b>LEFT HALF</b><div class="number-group"><span>38</span><span>12</span><span>27</span></div></div>
                <div class="split-panel"><b>RIGHT HALF</b><div class="number-group"><span>43</span><span>9</span><span>31</span></div></div>
            </div>
            <div class="walk-section-label">2. BASE CASE</div>
            <div class="single-groups">
                <div class="number-group singles"><span>38</span></div>
                <div class="number-group singles"><span>12</span></div>
                <div class="number-group singles"><span>27</span></div>
                <div class="number-group singles"><span>43</span></div>
                <div class="number-group singles"><span>9</span></div>
                <div class="number-group singles"><span>31</span></div>
            </div>

            <div class="walk-arrow">↓ <span>Merge the small groups into sorted halves</span></div>
            <div class="split-grid">
                <div class="split-panel"><b>SORTED LEFT</b><div class="number-group sorted"><span>38</span><span>27</span><span>12</span></div></div>
                <div class="split-panel"><b>SORTED RIGHT</b><div class="number-group sorted"><span>43</span><span>31</span><span>9</span></div></div>
            </div>

            <div class="walk-arrow">↓ <span>Compare the first remaining values and take the larger</span></div>
            <div class="walk-section-label">3. FINAL MERGE</div>
            <div class="merge-compare-table">
                <div class="merge-compare-header"><span>LEFT</span><span>RIGHT</span><span>OUTPUT</span></div>
                <div class="merge-compare-row"><span class="compare-values"><b class="chosen">38</b> · 27 · 12</span><span class="compare-values"><b class="chosen">43</b> · 31 · 9</span><span class="output-values">43</span><small>43 is larger → take 43.</small></div>
                <div class="merge-compare-row"><span class="compare-values"><b class="chosen">38</b> · 27 · 12</span><span class="compare-values"><b class="chosen">31</b> · 9</span><span class="output-values">43 · 38</span><small>38 is larger → take 38.</small></div>
                <div class="merge-compare-row"><span class="compare-values"><b class="chosen">27</b> · 12</span><span class="compare-values"><b class="chosen">31</b> · 9</span><span class="output-values">43 · 38 · 31</span><small>31 is larger → take 31.</small></div>
                <div class="merge-compare-row"><span class="compare-values"><b class="chosen">27</b> · 12</span><span class="compare-values"><b class="chosen">9</b></span><span class="output-values">43 · 38 · 31 · 27</span><small>27 is larger → take 27.</small></div>
                <div class="merge-compare-row"><span class="compare-values"><b class="chosen">12</b></span><span class="compare-values"><b class="chosen">9</b></span><span class="output-values">43 · 38 · 31 · 27 · 12</span><small>12 is larger → take 12.</small></div>
                <div class="merge-compare-row remainder-row"><span class="compare-values">—</span><span class="compare-values"><b>9 remains</b></span><span class="output-values">43 · 38 · 31 · 27 · 12 · 9</span><small>Append the leftover 9.</small></div>
            </div>

            <div class="final-walk-row">
                <div class="walk-section-label">4. SORTED RESULT</div>
                <div class="number-group final-numbers"><span>43</span><span>38</span><span>31</span><span>27</span><span>12</span><span>9</span></div>
            </div>
            <p class="walk-explain"><strong>Remember:</strong> split, sort the small groups, then repeatedly take the larger front value. ScholarSort uses this to rank applicants by score.</p>
        </div>

        <div class="learning-footer">
            <div><strong>O(n log n)</strong><span>Time</span></div>
            <div><strong>O(n)</strong><span>Extra space</span></div>
        </div>
    </section>
    """


# ============================================================
# 7. APPLICANT MANAGEMENT
# ============================================================

# Add a validated applicant and refresh every section that depends on the data.
def add_applicant(name, gpa, hours, essay, data):
    # Use an empty list if the application state has not been initialized.
    data = data or []

    try:
        applicant = create_applicant(name, gpa, hours, essay)

        if any(
            a["name"].casefold() == applicant["name"].casefold()
            for a in data
        ):
            raise ValueError("This applicant already exists.")

        # Keep the existing records and append the new applicant.
        updated = data + [applicant]

        return (
            updated,
            f"{applicant['name']} added successfully.",
            display_table(updated),
            gr.update(choices=[a["name"] for a in updated], value=None),
            display_ranking(merge_sort(updated), 3),
            visualize_merge_sort(updated)
        )

    except (ValueError, TypeError) as error:
        return (
            data,
            f"Error: {error}",
            display_table(data),
            gr.update(choices=[a["name"] for a in data], value=None),
            display_ranking(merge_sort(data), 3),
            visualize_merge_sort(data)
        )


# Remove the selected applicant and refresh the database, ranking and diagram.
def delete_applicant(selected, data):
    data = data or []

    if not selected:
        return (
            data,
            "Select an applicant to delete.",
            display_table(data),
            gr.update(choices=[a["name"] for a in data], value=None),
            display_ranking(merge_sort(data), 3),
            visualize_merge_sort(data)
        )

    # Keep every record except the applicant selected for deletion.
    updated = [a for a in data if a["name"] != selected]

    return (
        updated,
        f"{selected} was deleted.",
        display_table(updated),
        gr.update(choices=[a["name"] for a in updated], value=None),
        display_ranking(merge_sort(updated), 3),
        visualize_merge_sort(updated)
    )


# Refresh the shortlist when the user changes the slider.
def update_shortlist(data, top_n):
    # Gradio can briefly provide an empty value while the page is refreshing.
    # Use the default shortlist size in that case instead of raising an error.
    try:
        shortlist_count = int(float(top_n))
    except (TypeError, ValueError):
        shortlist_count = 3

    # Keep the requested shortlist size within the slider's allowed range.
    shortlist_count = max(1, min(100, shortlist_count))

    # Recalculate the ranking with the user's selected shortlist size.
    ranked = merge_sort(data or [])
    return display_ranking(ranked, shortlist_count)


# Generate the sorted applicant data and update the ranking displays.
def run_sort(data, top_n):
    ranked = merge_sort(data or [])

    return (
        display_table(ranked),
        display_ranking(ranked, top_n),
        visualize_merge_sort(data or [])
    )


# ============================================================
# 8. MERGE SORT QUIZ
# ============================================================

# Multiple-choice questions used by the Merge Sort learning challenge.
QUIZ = [
    {
        "q": "What is the first main step performed by Merge Sort?",
        "choices": [
            "Divide the list into smaller halves",
            "Find the largest value",
            "Swap adjacent elements",
            "Put the list in alphabetical order"
        ],
        "answer": "Divide the list into smaller halves",
        "why": "Merge Sort repeatedly divides the list into smaller sublists."
    },
    {
        "q": "When does the recursive division stop?",
        "choices": [
            "When the list has one element",
            "When the list has two elements",
            "When the list is already descending",
            "After five divisions"
        ],
        "answer": "When the list has one element",
        "why": "One element is already sorted. This is the base case."
    },
    {
        "q": "Which value comes first when comparing 92 and 85 in descending order?",
        "choices": ["92", "85", "Both", "Neither"],
        "answer": "92",
        "why": "Descending order places the higher score first."
    },
    {
        "q": "What happens during the merge step?",
        "choices": [
            "Sorted sublists are combined in order",
            "The list is divided again",
            "All values are reversed",
            "The first applicant is deleted"
        ],
        "answer": "Sorted sublists are combined in order",
        "why": "Merge Sort combines sorted sublists into a larger sorted list."
    },
    {
        "q": "What is the average-case time complexity of Merge Sort?",
        "choices": ["O(n log n)", "O(n²)", "O(1)", "O(log n)"],
        "answer": "O(n log n)",
        "why": "There are logarithmically many levels, each processing n elements."
    },
    {
        "q": "What is the auxiliary space complexity of this Merge Sort implementation?",
        "choices": ["O(n)", "O(1)", "O(n²)", "O(log n) only"],
        "answer": "O(n)",
        "why": "Additional lists are used to store merged elements."
    }
]


# Show the answer currently selected without submitting it.
def show_quiz_selection(choice):
    if not choice:
        return "<span class='quiz-hint'>Choose an answer above.</span>"

    return f"""
    <div class="selection-box">
        Your selected answer: <strong>{html.escape(choice)}</strong>
    </div>
    """


# Check an answer once, update the score and return explanatory feedback.
def submit_quiz(index, choice, score, already_submitted):
    if already_submitted:
        return (
            "<div class='quiz-hint'>Already submitted. Select NEXT QUESTION.</div>",
            score,
            True
        )

    if not choice:
        return (
            "<div class='quiz-wrong'>Select an answer before submitting.</div>",
            score,
            False
        )

    q = QUIZ[int(index) % len(QUIZ)]

    if choice == q["answer"]:
        new_score = int(score or 0) + 1

        message = f"""
        <div class="quiz-correct">
            <strong>Correct!</strong><br>
            {html.escape(q['why'])}
        </div>
        """
    else:
        new_score = int(score or 0)

        message = f"""
        <div class="quiz-wrong">
            <strong>Not quite.</strong><br>
            Correct answer: <strong>{html.escape(q['answer'])}</strong><br>
            {html.escape(q['why'])}
        </div>
        """

    return message, new_score, True


# Connect the quiz answer check to the visible score display.
def submit_and_display(index, choice, score, submitted):
    message, new_score, new_submitted = submit_quiz(
        index, choice, score, submitted
    )

    return (
        message,
        new_score,
        new_submitted,
        f"**Score: {new_score} / {len(QUIZ)}**"
    )


# Move forward only after the current answer has been submitted.
def next_quiz(index, score, already_submitted):
    if not already_submitted:
        return (
            f"QUESTION {int(index)+1} OF {len(QUIZ)}\n\n"
            f"{QUIZ[int(index) % len(QUIZ)]['q']}",
            gr.update(),
            "<div class='quiz-wrong'>Submit your answer first.</div>",
            index,
            score,
            False
        )

    new_index = int(index) + 1

    if new_index >= len(QUIZ):
        percent = round(int(score) / len(QUIZ) * 100)

        return (
            "CHALLENGE COMPLETED",
            gr.update(choices=[], value=None),
            f"""
            <div class="quiz-finish">
                <h3>Challenge complete!</h3>
                <p>Final score:
                <strong>{score}/{len(QUIZ)} ({percent}%)</strong></p>
                <p>You have completed the ScholarSort Merge Sort challenge.</p>
            </div>
            """,
            new_index,
            score,
            True
        )

    q = QUIZ[new_index]

    return (
        f"QUESTION {new_index+1} OF {len(QUIZ)}\n\n{q['q']}",
        gr.update(choices=q["choices"], value=None),
        "<span class='quiz-hint'>Choose an answer above.</span>",
        new_index,
        score,
        False
    )


# Reset the question number, score and submission status.
def restart_quiz():
    q = QUIZ[0]

    return (
        0,
        0,
        False,
        f"QUESTION 1 OF {len(QUIZ)}\n\n{q['q']}",
        gr.update(choices=q["choices"], value=None),
        "<span class='quiz-hint'>Choose an answer above.</span>",
        "**Score: 0 / 6**"
    )


# ============================================================
# 9. COMPLETE PINK GRADIENT CSS
# ============================================================

CSS = """

:root {
    color-scheme: light !important;
}

html, body, gradio-app {
    width: 100% !important;
    max-width: 100% !important;
    min-width: 0 !important;
    margin: 0 !important;
    padding: 0 !important;
    background: #FCE8F1 !important;
    overflow-x: hidden !important;
}

body {
    background: linear-gradient(
        120deg,
        #F9D7E6,
        #FFF8FB 55%,
        #F7D5E5
    ) fixed !important;
}

gradio-app {
    display: block !important;
}

.gradio-container,
.gradio-container .main,
.gradio-container .wrap,
.gradio-container .contain {
    width: 100% !important;
    max-width: none !important;
    min-width: 0 !important;
    margin: 0 !important;
    box-sizing: border-box !important;
}

.gradio-container {
    padding: 14px 18px 36px !important;
    background: linear-gradient(
        120deg,
        #F9D7E6,
        #FFF8FB 55%,
        #F7D5E5
    ) !important;
    color: #35212C !important;
}

.gradio-container .main {
    padding: 0 !important;
}

/* ============================================================
   HERO HEADER AND PROJECT TITLE
   ============================================================ */

.project-header {
    width: 100%;
    box-sizing: border-box;
    min-height: 300px;
    margin: 0 auto 24px;
    padding: 42px 24px;
    border: 1px solid #E5A0BE;
    border-radius: 20px;
    background: linear-gradient(
        115deg,
        #F7C7DC 0%,
        #FCE7F0 48%,
        #F2B9D2 100%
    );
    box-shadow: 0 8px 24px rgba(150,35,88,.08);
    display: flex;
    flex-direction: column;
    justify-content: center;
    align-items: center;
    text-align: center;
}

.project-header .university {
    color: #74183F;
    font-size: 12px;
    font-weight: 800;
    letter-spacing: 3px;
}

.project-header h1 {
    color: #A51D58 !important;
    font-size: clamp(36px,5vw,56px) !important;
    margin: 14px 0 !important;
}

.project-header h3 {
    color: #7C1B48 !important;
    margin: 4px 0 18px !important;
}

.project-header p {
    color: #442B38 !important;
    margin: 5px 0 !important;
}

.project-header .sparkles {
    color: #A51D58;
    font-size: 23px;
    margin-top: 14px;
}

/* ============================================================
   APPLICANT DATABASE TABLE
   ============================================================ */

.applicant-database,
.applicant-database > div,
.applicant-database .table-wrap,
.applicant-database .table-container {
    width: 100% !important;
    max-width: none !important;
    background: #FFF9FC !important;
    color: #30202A !important;
    border-color: #DFA9C2 !important;
    border-radius: 12px !important;
}

.applicant-database table,
.applicant-database [role="grid"],
.applicant-database [role="table"] {
    background: #FFF9FC !important;
    color: #30202A !important;
}

.applicant-database th,
.applicant-database [role="columnheader"] {
    background: #F4C5D9 !important;
    color: #71163F !important;
    font-weight: 800 !important;
    border-color: #DFA9C2 !important;
}

.applicant-database td,
.applicant-database [role="gridcell"] {
    background: #FFF9FC !important;
    color: #30202A !important;
    border-color: #E8C9D9 !important;
}

.applicant-database tr:nth-child(even) td {
    background: #FCEAF2 !important;
}

.applicant-database th *,
.applicant-database td * {
    color: #30202A !important;
}

/* ============================================================
   TEXT COLOURS AND READABILITY
   ============================================================ */

.gradio-container p,
.gradio-container label,
.gradio-container span,
.gradio-container small,
.gradio-container .prose {
    color: #35212C;
}

.gradio-container h1,
.gradio-container h2,
.gradio-container h3,
.gradio-container h4 {
    color: #A51D58 !important;
}

.gradio-container input,
.gradio-container textarea,
.gradio-container select {
    background: #FFFFFF !important;
    color: #30202A !important;
    border: 1px solid #D99AB8 !important;
}

/* ============================================================
   BUTTON STYLING AND HOVER STATES
   ============================================================ */

button.primary {
    background: linear-gradient(
        100deg,
        #E85B9D,
        #C2185B
    ) !important;
    color: #FFFFFF !important;
    font-weight: 800 !important;
    border: none !important;
}

button.primary:hover {
    background: #C2185B !important;
}

button.stop {
    background: #C2185B !important;
    color: white !important;
}

/* ============================================================
   SCHOLARSHIP RANKING CARDS
   ============================================================ */

.ranking-list {
    display: flex;
    flex-direction: column;
    gap: 9px;
}

.rank-card {
    display: flex;
    justify-content: space-between;
    align-items: center;
    gap: 14px;
    padding: 14px 16px;
    border-radius: 11px;
    border: 1px solid #f0a1c3;
}

.shortlisted {
    background: #f8c3d9;
}

.not-shortlisted {
    background: #ffedf4;
}

.rank-info {
    display: flex;
    flex-direction: column;
    gap: 4px;
}

.rank-info span,
.rank-info small {
    font-size: 12px;
}

.rank-score {
    color: #a91650;
    white-space: nowrap;
    font-size: 18px;
}

.empty-note {
    color: #85445f !important;
    padding: 12px;
}

/* ============================================================
   LIVE MERGE SORT TREE AND MERGE GROUPS
   ============================================================ */

.ms-wrap {
    width: 100%;
    box-sizing: border-box;
    background: linear-gradient(135deg,#fff0f7,#ffe1ed);
    color: #641b3d;
    border: 1px solid #f0a1c3;
    border-radius: 16px;
    padding: 22px 18px;
    overflow: hidden;
}

.ms-title {
    text-align: center;
    color: #c2185b;
    font-size: 21px;
    font-weight: 850;
    margin: 0;
}

.ms-subtitle {
    text-align: center;
    color: #85445f;
    font-size: 12px;
    margin: 6px 0 22px;
}

.ms-heading {
    color: #c2185b;
    font-size: 13px;
    font-weight: 850;
    margin: 20px 0 10px;
}

.tree-scroll {
    width: 100%;
    overflow-x: auto;
    padding: 5px 4px 20px;
}

.tree-root {
    display: flex;
    justify-content: center;
    width: max-content;
    min-width: 100%;
}

.tree-node {
    display: flex;
    flex-direction: column;
    align-items: center;
    flex: 0 0 auto;
    position: relative;
    padding: 0 7px;
}

.group-card {
    box-sizing: border-box;
    border: 1px solid #ee8db8;
    border-radius: 9px;
    background: #ffe2ef;
    padding: 9px 8px;
    text-align: center;
    width: max-content;
}

.original-group {
    background: #ffd1e4;
    border-color: #df4f91;
}

.group-label {
    color: #9f174e;
    font-size: 9px;
    font-weight: 850;
    margin-bottom: 8px;
}

.people-grid {
    display: flex;
    gap: 7px;
    justify-content: center;
}

.person {
    min-width: 88px;
    min-height: 49px;
    box-sizing: border-box;
    padding: 7px 5px;
    border-radius: 7px;
    background: #f5a8ca;
    border: 1px solid #f8c6dc;
    color: #641b3d;
    display: flex;
    flex-direction: column;
    justify-content: center;
    align-items: center;
    gap: 5px;
    text-align: center;
}

.person b {
    font-size: 10px;
    line-height: 1.2;
    overflow-wrap: anywhere;
}

.person span {
    font-size: 9px;
    white-space: nowrap;
}

.tree-children {
    display: flex;
    justify-content: center;
    align-items: flex-start;
    gap: 16px;
    position: relative;
    padding-top: 31px;
}

.tree-children:before {
    content: "";
    position: absolute;
    top: 0;
    left: 25%;
    right: 25%;
    border-top: 2px solid #e878a8;
}

.tree-children > .tree-node:before {
    content: "";
    position: absolute;
    top: 0;
    left: 50%;
    height: 31px;
    border-left: 2px solid #e878a8;
}

.merge-stage {
    margin-top: 18px;
}

.merge-stage h4 {
    color: #c2185b;
    font-size: 13px;
    margin: 0 0 9px;
}

.merge-groups {
    display: flex;
    flex-wrap: nowrap;
    align-items: flex-start;
    justify-content: center;
    gap: 14px;
    overflow-x: auto;
    padding: 3px 2px 12px;
}

.merge-group {
    background: #ffeaf2;
    border: 2px solid #e878a8;
    border-radius: 12px;
}

.merge-group .person {
    background: #f8bfd7;
}

.final-block {
    margin-top: 20px;
    padding-top: 16px;
    border-top: 1px solid #f0a1c3;
}

.final-block h4 {
    color: #c2185b;
    font-size: 13px;
}

.final-list {
    display: flex;
    flex-wrap: nowrap;
    gap: 8px;
    overflow-x: auto;
}

.final-person {
    background: #df4f91;
    min-width: 105px;
}

/* EDUCATIONAL GRAPHS */

.merge-explanation {
    background: linear-gradient(135deg,#fff0f7,#ffe5f0);
    border: 1px solid #f0a1c3;
    border-radius: 16px;
    padding: 20px;
    color: #641b3d;
}

.merge-intro {
    text-align: center;
    margin-bottom: 22px;
}

.merge-intro h2 {
    color: #c2185b;
    font-size: 23px;
}

.merge-intro p {
    color: #85445f;
    font-size: 13px;
}

.merge-graph-card {
    background: #ffe5ef;
    border: 1px solid #f0a1c3;
    border-radius: 13px;
    padding: 17px;
    margin: 15px 0;
}

.merge-graph-card h3 {
    color: #c2185b;
    font-size: 15px;
}

.merge-graph-card p {
    color: #85445f;
    font-size: 12px;
}

.merge-graph-scroll {
    width: 100%;
    overflow-x: auto;
}

.merge-graph-scroll svg {
    display: block;
    width: 100%;
    min-width: 500px;
    max-width: 760px;
    margin: auto;
}

.merge-final-note {
    background: #ffd1e4;
    border: 1px solid #df4f91;
    padding: 17px;
    border-radius: 12px;
    text-align: center;
    margin-top: 20px;
}

.merge-final-note h3 {
    color: #a91650;
}

.merge-final-note strong {
    color: #9f174e;
    font-size: 23px;
    letter-spacing: 5px;
}

/* ============================================================
   MERGE SORT QUIZ COMPONENTS
   ============================================================ */

.quiz-radio,
.quiz-radio > div {
    width: 100% !important;
}

.quiz-radio [role='radiogroup'] {
    display: flex !important;
    flex-direction: column !important;
    align-items: stretch !important;
    gap: 10px !important;
    width: 100% !important;
}

.quiz-radio label {
    display: flex !important;
    align-items: center !important;
    width: 100% !important;
    box-sizing: border-box !important;
    padding: 13px 15px !important;
    border: 1px solid #f0a1c3 !important;
    border-radius: 10px !important;
    background: #ffe2ef !important;
    cursor: pointer !important;
    white-space: normal !important;
}

.quiz-radio label:has(input:checked) {
    background: #ffd1e4 !important;
    border: 2px solid #c2185b !important;
}

.quiz-radio input[type='radio'] {
    accent-color: #c2185b !important;
}

.quiz-hint {
    color: #85445f !important;
}

.selection-box,
.quiz-correct,
.quiz-wrong,
.quiz-finish {
    padding: 14px 16px;
    border-radius: 10px;
    margin: 8px 0;
    line-height: 1.6;
}

/* Keep the selected-answer message clearly readable on the pink panel. */
.selection-box {
    background: #ffd9e8;
    border: 1px solid #df4f91;
    color: #35212C !important;
    opacity: 1 !important;
}
.selection-box *,
.selection-box strong {
    color: #35212C !important;
    opacity: 1 !important;
}
.selection-box strong {
    color: #74163F !important;
    font-weight: 800 !important;
}

/* Make the quiz instruction visible before an answer is selected. */
.quiz-hint {
    color: #49313D !important;
    opacity: 1 !important;
}

.quiz-correct {
    background: #e2f5e9;
    border: 1px solid #65ae83;
}

.quiz-wrong {
    background: #ffe1ec;
    border: 1px solid #df4f91;
}

.quiz-finish {
    background: #ffd9e8;
    border: 1px solid #df4f91;
    text-align: center;
}

/* Keep quiz feedback readable against the pink feedback panels. */
.quiz-correct,
.quiz-wrong,
.quiz-finish {
    color: #35212C !important;
}
.quiz-correct *,
.quiz-wrong *,
.quiz-finish * {
    color: #35212C !important;
    opacity: 1 !important;
}
.quiz-correct strong,
.quiz-wrong strong,
.quiz-finish strong {
    color: #74163F !important;
    font-weight: 800 !important;
}

/* ============================================================
   INTRODUCTORY MERGE SORT EXPLANATION
   ============================================================ */

.merge-learning {
    width: 100%;
    box-sizing: border-box;
    margin: 22px 0 28px;
    padding: 22px;
    border: 1px solid #C96A93;
    border-radius: 18px;
    background: linear-gradient(135deg, #FFE5EF 0%, #FAD0E1 55%, #F8DCE8 100%);
    color: #38202C;
}
.learning-heading { max-width: 850px; margin: 0 auto 18px; text-align: center; }
.learning-kicker { color: #8F174C; font-size: 10px; font-weight: 900; letter-spacing: 2px; }
.learning-heading h2 { margin: 7px 0 8px; color: #8F174C !important; font-size: 23px; }
.learning-heading p { margin: 0; color: #38202C; font-size: 13px; line-height: 1.6; }
.learning-steps { display: grid; grid-template-columns: repeat(3,minmax(0,1fr)); gap: 10px; margin: 18px 0; }
.learning-step { padding: 12px; border: 1px solid #E2A0BC; border-radius: 12px; background: rgba(255,250,252,.75); }
.learning-step .step-number { display: block; color: #C2185B; font-size: 10px; font-weight: 900; letter-spacing: 1px; margin-bottom: 5px; }
.learning-step strong { color: #74163F; font-size: 11px; letter-spacing: .5px; }
.learning-step p { color: #49313D; font-size: 11px; line-height: 1.45; margin: 5px 0 0; }
.walkthrough { max-width: 760px; margin: 0 auto; padding: 16px; border: 1px solid #E2A0BC; border-radius: 14px; background: rgba(255,250,252,.78); }
.walkthrough-top { display: flex; justify-content: space-between; align-items: center; gap: 10px; margin-bottom: 12px; }
.walkthrough-top h3 { margin: 4px 0 0; color: #74163F !important; font-size: 16px; }
.order-pill { padding: 5px 9px; border-radius: 20px; background: #74163F; color: white !important; font-size: 9px; font-weight: 800; letter-spacing: .7px; white-space: nowrap; }
.walk-row { display: flex; align-items: center; justify-content: center; gap: 10px; min-height: 39px; flex-wrap: wrap; }
.walk-label { width: 76px; color: #8F174C; font-size: 9px; font-weight: 900; letter-spacing: 1px; text-align: right; }
.number-group { display: flex; gap: 5px; justify-content: center; flex-wrap: wrap; }
.number-group span { display: grid; place-items: center; width: 35px; height: 31px; border-radius: 7px; border: 1px solid #D77BA2; background: #F8C3D9; color: #50152F; font-size: 12px; font-weight: 900; }
.number-group.original span { background: #F1B0CC; }
.number-group.singles span { background: #FFF0F6; }
.number-group.sorted span { background: #E99ABD; }
.number-group.final-numbers span { background: #74163F; color: white; border-color: #74163F; }
.split-mark { color: #A52A61; font-weight: 900; }
.walk-arrow { text-align: center; color: #A52A61; font-size: 17px; line-height: 1.25; margin: 3px 0; }
.walk-arrow span { display: block; color: #765665; font-size: 10px; font-weight: 600; }

.walk-section-label { color: #8F174C; font-size: 10px; font-weight: 900; letter-spacing: .8px; margin: 13px 0 8px; text-align: center; }
.split-grid, .pair-merge-grid { display: grid; grid-template-columns: 1fr 1fr; gap: 10px; margin: 8px 0; }
.split-panel, .pair-merge-card { min-width: 0; padding: 11px; border: 1px solid #E2A0BC; border-radius: 10px; background: rgba(255,255,255,.72); text-align: center; }
.split-panel > b, .pair-merge-card > b { display: block; color: #8F174C; font-size: 10px; letter-spacing: .7px; margin-bottom: 7px; }
.single-groups { display: flex; justify-content: center; flex-wrap: wrap; gap: 8px; }
.pair-merge-card p { color: #765665; font-size: 10px; line-height: 1.4; margin: 7px 0; }
.merge-equation { display: flex; justify-content: center; align-items: center; flex-wrap: wrap; gap: 5px; margin: 6px 0 10px; color: #50152F; font-size: 10px; }
.merge-equation span { padding: 5px 7px; border-radius: 6px; background: #F8C3D9; }
.merge-equation i { color: #A52A61; font-style: normal; font-weight: 900; }
.merge-equation strong { color: #74163F; }
.merge-compare-table { border: 1px solid #E2A0BC; border-radius: 10px; overflow: hidden; }
.merge-compare-header, .merge-compare-row { display: grid; grid-template-columns: 1fr 1fr 1.35fr; gap: 7px; align-items: center; padding: 9px; }
.merge-compare-header { background: #74163F; color: white; font-size: 9px; font-weight: 900; letter-spacing: .5px; text-align: center; }
.merge-compare-row { position: relative; background: rgba(255,255,255,.78); border-top: 1px solid #F0D0DE; text-align: center; padding-bottom: 23px; }
.compare-values { color: #765665; font-size: 10px; line-height: 1.7; }
.compare-values .chosen { display: inline-block; padding: 3px 6px; border-radius: 5px; background: #74163F; color: white; }
.output-values { color: #74163F; font-size: 10px; font-weight: 900; line-height: 1.7; }
.merge-compare-row small { position: absolute; bottom: 4px; left: 8px; right: 8px; color: #765665; font-size: 9px; }
.remainder-row { background: #FCE3ED; }
.walk-explain { margin: 13px 0 0; padding: 11px; border-radius: 9px; background: #FCE3ED; color: #49313D; font-size: 11px; line-height: 1.55; }
.walk-explain strong { color: #74163F; }

.final-walk-row { padding: 8px 0 2px; border-top: 1px solid #E8B6CB; margin-top: 5px; }
.learning-footer { max-width: 760px; margin: 13px auto 0; display: flex; align-items: center; justify-content: center; gap: 24px; flex-wrap: wrap; }
.learning-footer div { display: flex; flex-direction: column; align-items: center; gap: 2px; }
.learning-footer strong { color: #8F174C; font-size: 17px; }
.learning-footer span { color: #765665; font-size: 10px; }
.learning-footer p { flex-basis: 100%; margin: 2px 0 0; text-align: center; color: #49313D; font-size: 11px; line-height: 1.5; }

/* ============================================================
   RESPONSIVE LAYOUT FOR SMALL SCREENS
   ============================================================ */

@media(max-width:650px) {
    .merge-learning { padding: 15px 11px; }
    .learning-steps { grid-template-columns: 1fr; gap: 7px; }
    .learning-step { padding: 10px; }
    .walkthrough { padding: 11px 7px; }
    .walk-label { width: 100%; text-align: center; }
    .walk-row { gap: 6px; }
    .number-group span { width: 31px; height: 29px; }
    .walkthrough-top { align-items: flex-start; flex-direction: column; }
    .split-grid, .pair-merge-grid { grid-template-columns: 1fr; }
    .merge-compare-header, .merge-compare-row { grid-template-columns: 1fr 1fr 1.15fr; gap: 3px; padding-left: 5px; padding-right: 5px; }
    .merge-compare-header { font-size: 8px; }
    .compare-values, .output-values { font-size: 9px; }

    .gradio-container {
        padding: 12px !important;
    }

    .rank-card {
        align-items: flex-start;
    }

    .rank-score {
        font-size: 15px;
    }

    .project-header {
        min-height: 240px;
    }
}

/* ============================================================
   FINAL PINK THEME OVERRIDES
   Replace Gradio's default dark/slate component surfaces.
   ============================================================ */

:root {
    color-scheme: light !important;
    --body-background-fill: #FFF0F6 !important;
    --body-text-color: #24131B !important;
    --block-background-fill: #FFE0EC !important;
    --block-label-text-color: #24131B !important;
    --block-title-text-color: #8F174C !important;
    --input-background-fill: #FFFFFF !important;
    --input-text-color: #24131B !important;
    --input-border-color: #D96B9C !important;
    --border-color-primary: #D96B9C !important;
    --panel-background-fill: #FFE0EC !important;
    --checkbox-label-background-fill: #FFE0EC !important;
}

html, body, gradio-app,
.gradio-container,
.gradio-container .main,
.gradio-container .wrap,
.gradio-container .contain {
    background: #FFF0F6 !important;
    color: #24131B !important;
}

.gradio-container {
    background: linear-gradient(135deg, #FAD0E1 0%, #FFF0F6 48%, #F7C1D8 100%) !important;
    color: #24131B !important;
}

/* All standard Gradio component cards and form panels */
.gradio-container .block,
.gradio-container [data-testid="block"],
.gradio-container [data-testid="form"],
.gradio-container .form,
.gradio-container .panel,
.gradio-container .input-container,
.gradio-container .accordion,
.gradio-container .wrap-inner {
    background-color: #FFE4EF !important;
    color: #24131B !important;
    border-color: #E5A0BE !important;
}

/* Make ordinary labels and text readable in black */
.gradio-container label,
.gradio-container p,
.gradio-container span,
.gradio-container small,
.gradio-container strong,
.gradio-container .prose,
.gradio-container [data-testid="block-info"],
.gradio-container .wrap label,
.gradio-container .form label {
    color: #24131B !important;
}

.gradio-container h1,
.gradio-container h2,
.gradio-container h3,
.gradio-container h4,
.gradio-container legend {
    color: #9F174F !important;
}

/* Input fields stay white with black text */
.gradio-container input,
.gradio-container textarea,
.gradio-container select,
.gradio-container [role="textbox"],
.gradio-container [role="combobox"] {
    background: #FFFFFF !important;
    color: #24131B !important;
    border: 1px solid #D96B9C !important;
    opacity: 1 !important;
}

.gradio-container input::placeholder,
.gradio-container textarea::placeholder {
    color: #765665 !important;
    opacity: 1 !important;
}

/* Dropdown menus and their options */
.gradio-container [role="listbox"],
.gradio-container [role="option"],
.gradio-container .options,
.gradio-container .dropdown-menu {
    background: #FFF5F9 !important;
    color: #24131B !important;
}

.gradio-container [role="option"]:hover,
.gradio-container [role="option"][aria-selected="true"] {
    background: #F7C1D8 !important;
    color: #24131B !important;
}

/* Pink buttons retain white lettering for contrast */
.gradio-container button,
.gradio-container button span {
    color: #24131B !important;
}

.gradio-container button.primary,
.gradio-container button.primary span,
.gradio-container button.stop,
.gradio-container button.stop span {
    color: #FFFFFF !important;
}

.gradio-container button.primary {
    background: linear-gradient(100deg, #E94F98, #C2185B) !important;
    border: none !important;
}

.gradio-container button.secondary {
    background: #F7C1D8 !important;
    border: 1px solid #D96B9C !important;
}

/* Radio choices and checkboxes */
.gradio-container [role="radio"],
.gradio-container [role="checkbox"],
.gradio-container .wrap label {
    color: #24131B !important;
}

.gradio-container input[type="radio"],
.gradio-container input[type="checkbox"] {
    accent-color: #C2185B !important;
}

footer,
.built-with,
.api-docs {
    display: none !important;
}

/* Scoring information table */
.scoring-information-card, .merge-sort-info-card {
    width: 100%; box-sizing: border-box; padding: 24px;
    border: 1px solid #d96b9e; border-radius: 16px;
    background: linear-gradient(145deg, #ffd5e7 0%, #ffeaf2 100%);
    color: #38202c; box-shadow: 0 8px 22px rgba(150, 35, 91, .10);
}
.scoring-information-card h3, .merge-sort-info-card h2 {
    margin: 0 0 18px; color: #941b59; font-weight: 800;
}
.scoring-table { width: 100%; border-collapse: collapse; table-layout: fixed;
    background: rgba(255,255,255,.42); border: 1px solid #d96b9e;
    border-radius: 10px; overflow: hidden; }
.scoring-table th, .scoring-table td { padding: 12px 14px; text-align: left;
    border-bottom: 1px solid rgba(148, 27, 89, .20); }
.scoring-table th { color: #941b59; background: rgba(255,255,255,.55); }
.scoring-table th:last-child, .scoring-table td:last-child { text-align: right; width: 28%; }
.scoring-table td strong { color: #941b59; }
.scoring-table tbody tr:last-child td { border-bottom: 0; }
.scoring-total { margin-top: 18px; font-size: 1.05rem; }
.scoring-information-card p { margin: 12px 0 0; }
.merge-sort-info-card p { line-height: 1.65; margin: 10px 0; }
.complexity-details { margin-top: 18px; padding: 14px 18px;
    border-radius: 12px; background: rgba(255,255,255,.58); }
.complexity-details p { display: flex; flex-wrap: wrap; justify-content: space-between;
    gap: 8px; margin: 10px 0; }
.complexity-details span { color: #941b59; font-weight: 800; }
.numeric-entry input { background: #fff !important; }

/* FINAL FIX: force scoring table labels to remain visible */
.scoring-information-card table.scoring-table,
.scoring-information-card table.scoring-table th,
.scoring-information-card table.scoring-table td,
.scoring-information-card table.scoring-table td:first-child,
.scoring-information-card table.scoring-table td:last-child {
    color: #38202c !important;
    opacity: 1 !important;
    visibility: visible !important;
    font-size: 16px !important;
    text-indent: 0 !important;
}
.scoring-information-card table.scoring-table td {
    background: rgba(255,255,255,.24) !important;
}
.scoring-information-card table.scoring-table th {
    color: #941b59 !important;
}

/* Keep Merge Sort labels and values together */
.merge-sort-info-card .complexity-details {
    width: fit-content !important;
    max-width: 100% !important;
    box-sizing: border-box !important;
}
.merge-sort-info-card .complexity-details p {
    display: grid !important;
    grid-template-columns: minmax(210px, max-content) max-content !important;
    justify-content: start !important;
    align-items: baseline !important;
    column-gap: 22px !important;
    row-gap: 4px !important;
    margin: 10px 0 !important;
}
.merge-sort-info-card .complexity-details p strong,
.merge-sort-info-card .complexity-details p span {
    color: #38202c !important;
    white-space: nowrap !important;
}
@media (max-width: 600px) {
    .merge-sort-info-card .complexity-details p {
        grid-template-columns: 1fr !important;
        row-gap: 2px !important;
    }
}


/* REMOVE WHITE STRIPS BETWEEN GRADIO SECTIONS */
.gradio-container,
.gradio-container .main,
.gradio-container .wrap,
.gradio-container .contain,
.gradio-container .gap,
.gradio-container .form,
.gradio-container .prose,
.gradio-container [data-testid="block"],
.gradio-container [data-testid="row"],
.gradio-container [data-testid="column"],
.gradio-container .block,
.gradio-container .row,
.gradio-container .column {
    background-color: transparent !important;
}

/* Keep the page background continuous behind all components */
.gradio-container {
    background: linear-gradient(135deg, #FAD0E1 0%, #FFF0F6 48%, #F7C1D8 100%) !important;
}

/* Remove default white panel fills and excess spacing on text sections */
.gradio-container .prose,
.gradio-container .prose h1,
.gradio-container .prose h2,
.gradio-container .prose h3 {
    background: transparent !important;
    box-shadow: none !important;
}
.gradio-container .prose {
    margin-top: 0 !important;
    margin-bottom: 0 !important;
    padding-top: 0 !important;
    padding-bottom: 0 !important;
}

/* Preserve the designed pink cards */
.scoring-information-card,
.merge-sort-info-card,
.merge-explanation,
.merge-graph-card,
.ms-wrap,
.rank-card,
.selection-box,
.quiz-correct,
.quiz-wrong,
.quiz-finish {
    background-color: initial;
}

/* ============================================================
   SCHOLARSORT HERO — CODE-BUILT CENTERED DESIGN
   ============================================================ */
.scholar-hero {
    position: relative; isolation: isolate; overflow: hidden;
    width: 100%; min-height: 390px; box-sizing: border-box;
    margin: 0 auto 24px; padding: 37px 25px 30px;
    border-radius: 23px; border: 1px solid #D85B91;
    background: radial-gradient(ellipse at 8% 10%, rgba(255,137,190,.30), transparent 38%),
                radial-gradient(ellipse at 95% 80%, rgba(255,105,169,.30), transparent 40%),
                linear-gradient(115deg,#74163F 0%,#59102F 48%,#941D53 100%);
    box-shadow: 0 14px 35px rgba(103,17,58,.20);
    display: flex; flex-direction: column; align-items: center;
    justify-content: center; text-align: center;
}
.scholar-hero .university-label {
    color: #FFE0ED !important; font-size: 12px; font-weight: 800;
    letter-spacing: 4px; margin-bottom: 24px; text-transform: uppercase;
}
.scholar-hero .university-label::before,
.scholar-hero .university-label::after {
    content: ""; display: inline-block; vertical-align: middle;
    width: 55px; height: 1px; background: #F5A1C3; margin: 0 18px;
}
.scholar-hero h1 {
    color: #FFF5F9 !important; font-family: Georgia,'Times New Roman',serif !important;
    font-size: clamp(43px,6vw,76px) !important; font-weight: 700 !important;
    letter-spacing: 2px; line-height: 1.1; margin: 0 0 17px !important;
    text-shadow: 0 4px 15px rgba(30,0,15,.15);
}
.scholar-hero .title-line {
    width: 320px; max-width: 55%; height: 3px; border-radius: 50%;
    background: linear-gradient(90deg,transparent,#F69BC1,transparent);
    margin: -7px auto 17px;
}
.scholar-hero .subtitle {
    display: inline-block; background: linear-gradient(90deg,#F6A1C3,#FFD0E1,#F6A1C3);
    color: #77183F !important; padding: 10px 35px; border-radius: 40px;
    font-family: Georgia,serif; font-size: 19px; font-weight: 600;
    margin: 0 0 20px; box-shadow: 0 5px 15px rgba(30,0,15,.16);
}
.scholar-hero .project-type {
    color: #FFF5F9 !important; font-size: 16px; font-weight: 800;
    letter-spacing: .5px; margin: 0 0 14px !important;
}
.scholar-hero .author {
    color: #F9DCE8 !important; font-size: 15px; margin: 0 0 18px !important;
}
.scholar-hero .author strong { color: #FFFFFF !important; font-weight: 800; }
.scholar-hero .description {
    color: #FCE8F0 !important; font-size: 15px; font-style: italic; margin: 0 0 28px !important;
}
.scholar-hero .ornament { color: #FFD2E3; font-size: 25px; letter-spacing: 12px; margin: 0; }
.scholar-hero .bottom-waves {
    position: absolute; z-index: -1; bottom: 0; left: 0; width: 100%;
    height: 115px; opacity: .85; pointer-events: none;
}
@media(max-width:650px) {
    .scholar-hero { min-height: 370px; padding: 30px 15px; }
    .scholar-hero .university-label { font-size: 9px; letter-spacing: 2px; }
    .scholar-hero .university-label::before,
    .scholar-hero .university-label::after { width: 15px; margin: 0 7px; }
    .scholar-hero .subtitle { font-size: 14px; padding: 10px 16px; }
    .scholar-hero .description { font-size: 12px; }
}

"""


# ============================================================
# 10. BUILD THE COMPLETE GRADIO APPLICATION
# ============================================================

# Create the Gradio page and define the application layout.
with gr.Blocks(
    title="ScholarSort | CISC 121 Final Project",
    fill_width=True
) as app:

    # Store applicant records so button actions can update shared app data.
    applicants = gr.State(STARTER.copy())

    # --------------------------------------------------------
    # PROJECT HEADER
    # --------------------------------------------------------

    gr.HTML("""
    <div class="scholar-hero">
        <div class="university-label">QUEEN'S UNIVERSITY | CISC 121</div>
        <h1>SCHOLARSORT</h1>
        <div class="title-line"></div>
        <div class="subtitle">Scholarship Applicant Ranking System</div>
        <p class="project-type">CISC 121 FINAL PROJECT</p>
        <p class="author"><strong>Sanya Shah</strong> | 20621675</p>
        <p class="description">A scholarship ranking system using the Merge Sort algorithm.</p>
        <div class="ornament">✧ ✦ ✧</div>
        <svg class="bottom-waves" viewBox="0 0 1400 150" preserveAspectRatio="none" xmlns="http://www.w3.org/2000/svg">
            <path d="M0 35 C220 100 270 150 520 115 S900 15 1100 65 S1300 125 1400 30 L1400 150 L0 150 Z" fill="#D94D8B" opacity=".38"/>
            <path d="M0 80 C200 10 340 145 580 130 S920 65 1120 100 S1300 15 1400 65" fill="none" stroke="#FFB5D2" stroke-width="2" opacity=".8"/>
            <path d="M0 110 C250 50 340 170 650 135 S1050 80 1400 110" fill="none" stroke="#F78DB9" stroke-width="12" opacity=".35"/>
        </svg>
    </div>
    """)

    # --------------------------------------------------------
    # ABOUT
    # --------------------------------------------------------

    gr.Markdown("""
    ## ABOUT THE PROJECT

    ScholarSort evaluates scholarship applicants using academic
    performance, volunteer experience and essay performance.

    It calculates a weighted score and uses **Merge Sort**
    to rank applicants from highest to lowest.
    """)

    # --------------------------------------------------------
    # MERGE SORT EXPLANATION — INTRODUCED EARLY
    # --------------------------------------------------------

    gr.HTML(merge_sort_explanation())

    # --------------------------------------------------------
    # SCORING SYSTEM
    # --------------------------------------------------------

    gr.Markdown("## THE SCORING SYSTEM")

    with gr.Row():
        gr.HTML("""
        <div style="background:linear-gradient(135deg,#ffe0ed,#fff4f8);
        padding:18px;border-radius:16px;border:1px solid #f0a1c3;
        width:100%;">
            <h2>40%</h2>
            <b>GPA</b>
            <p>Academic performance</p>
        </div>
        """)

        gr.HTML("""
        <div style="background:linear-gradient(135deg,#ffe0ed,#fff4f8);
        padding:18px;border-radius:16px;border:1px solid #f0a1c3;
        width:100%;">
            <h2>20%</h2>
            <b>Volunteer Hours</b>
            <p>Community involvement</p>
        </div>
        """)

        gr.HTML("""
        <div style="background:linear-gradient(135deg,#ffe0ed,#fff4f8);
        padding:18px;border-radius:16px;border:1px solid #f0a1c3;
        width:100%;">
            <h2>40%</h2>
            <b>Essay Score</b>
            <p>Written performance</p>
        </div>
        """)

    # --------------------------------------------------------
    # APPLICATION
    # --------------------------------------------------------

    gr.Markdown("""
    ---

    # SCHOLARSORT APPLICATION

    Add, manage and rank scholarship applicants below.
    """)

    # --------------------------------------------------------
    # ADD APPLICANT
    # --------------------------------------------------------

    gr.Markdown("## 1. ADD A NEW APPLICANT")

    with gr.Row():

        with gr.Column():
            name = gr.Textbox(
                label="Applicant Name",
                placeholder="Enter full name"
            )

            gpa = gr.Textbox(
                label="GPA (out of 4.3)",
                value="",
                placeholder="Enter GPA (0–4.3)",
                elem_classes=["numeric-entry"]
            )

            hours = gr.Textbox(
                label="Volunteer Hours",
                value="",
                placeholder="Enter volunteer hours",
                elem_classes=["numeric-entry"]
            )

            essay = gr.Textbox(
                label="Essay Score (out of 100)",
                value="",
                placeholder="Enter essay score (0–100)",
                elem_classes=["numeric-entry"]
            )

            add_button = gr.Button(
                "ADD APPLICANT",
                variant="primary"
            )

            add_status = gr.Textbox(
                label="Applicant Status",
                interactive=False
            )

        with gr.Column():
            gr.HTML("""
            <div class="scoring-information-card">
                <h3>SCORING INFORMATION</h3>
                <table class="scoring-table">
                    <thead><tr><th>Criteria</th><th>Weight</th></tr></thead>
                    <tbody>
                        <tr><td style="color:#38202c !important;">GPA</td><td style="color:#38202c !important;"><strong>40%</strong></td></tr>
                        <tr><td style="color:#38202c !important;">Volunteer Hours</td><td style="color:#38202c !important;"><strong>20%</strong></td></tr>
                        <tr><td style="color:#38202c !important;">Essay Score</td><td style="color:#38202c !important;"><strong>40%</strong></td></tr>
                    </tbody>
                </table>
                <div class="scoring-total"><strong>Maximum score: 100</strong></div>
                <p>Volunteer hours are capped at 100.</p>
            </div>
            """)

    # --------------------------------------------------------
    # APPLICANT DATABASE
    # --------------------------------------------------------

    gr.Markdown("## 2. APPLICANT DATABASE")

    database = gr.Dataframe(
        headers=[
            "Name",
            "GPA",
            "Volunteer Hours",
            "Essay Score",
            "Final Score"
        ],
        value=display_table(STARTER),
        interactive=False,
        elem_classes=["applicant-database"]
    )

    # --------------------------------------------------------
    # DELETE APPLICANT
    # --------------------------------------------------------

    gr.Markdown("""
    ## 3. MANAGE APPLICANTS

    Select an applicant if you want to remove them from the database.
    """)

    delete_dropdown = gr.Dropdown(
        choices=[a["name"] for a in STARTER],
        label="Select Applicant to Delete",
        value=None
    )

    delete_button = gr.Button(
        "DELETE SELECTED APPLICANT",
        variant="stop"
    )

    delete_status = gr.Textbox(
        label="Deletion Status",
        interactive=False
    )

    # --------------------------------------------------------
    # SCHOLARSHIP RANKING
    # --------------------------------------------------------

    gr.Markdown("## 4. SCHOLARSHIP RANKING")

    with gr.Row():
        top_n = gr.Slider(
            minimum=1,
            maximum=10,
            value=3,
            step=1,
            label="Number of Shortlisted Applicants",
            interactive=True
        )

    ranking = gr.HTML(
        value=display_ranking(merge_sort(STARTER), 3)
    )

    # Dragging the slider updates the shortlist when the drag is released.
    top_n.release(
        fn=update_shortlist,
        inputs=[applicants, top_n],
        outputs=ranking
    )

    # --------------------------------------------------------
    # LIVE VISUALIZATION
    # --------------------------------------------------------

    gr.Markdown("""
    ## 5. MERGE SORT VISUALIZATION

    The diagram displays recursive divisions, individual applicants,
    sorted merge groups and the final ranking.
    """)

    visualization = gr.HTML(
        value=visualize_merge_sort(STARTER)
    )

    # --------------------------------------------------------
    # CONNECT APPLICANT BUTTONS
    # --------------------------------------------------------

    # Adding an applicant refreshes the database, shortlist and diagram.
    add_button.click(
        fn=add_applicant,
        inputs=[name, gpa, hours, essay, applicants],
        outputs=[
            applicants,
            add_status,
            database,
            delete_dropdown,
            ranking,
            visualization
        ]
    )

    # Deleting an applicant refreshes the same connected displays.
    delete_button.click(
        fn=delete_applicant,
        inputs=[delete_dropdown, applicants],
        outputs=[
            applicants,
            delete_status,
            database,
            delete_dropdown,
            ranking,
            visualization
        ]
    )

    # --------------------------------------------------------
    # MERGE SORT QUIZ
    # --------------------------------------------------------

    gr.Markdown("""
    ---

    # 6. MERGE SORT CHALLENGE

    Test your understanding of Merge Sort.

    Select an answer, submit it, read the explanation,
    and continue to the next question.
    """)

    # Keep quiz progress and score between button interactions.
    quiz_index = gr.State(0)
    quiz_score = gr.State(0)
    quiz_submitted = gr.State(False)

    quiz_question_display = gr.Markdown(
        f"QUESTION 1 OF {len(QUIZ)}\n\n{QUIZ[0]['q']}"
    )

    quiz_radio = gr.Radio(
        choices=QUIZ[0]["choices"],
        label="Choose your answer",
        value=None,
        interactive=True,
        elem_classes=["quiz-radio"]
    )

    selection_feedback = gr.HTML(
        "<span class='quiz-hint'>Choose an answer above.</span>"
    )

    with gr.Row():

        submit_answer = gr.Button(
            "SUBMIT ANSWER",
            variant="primary"
        )

        next_question = gr.Button(
            "NEXT QUESTION",
            variant="secondary"
        )

        restart_challenge = gr.Button(
            "RESTART CHALLENGE",
            variant="secondary"
        )

    quiz_feedback = gr.HTML()

    quiz_score_display = gr.Markdown("**Score: 0 / 6**")

    # Show a confirmation when the user selects an answer.
    quiz_radio.change(
        fn=show_quiz_selection,
        inputs=quiz_radio,
        outputs=selection_feedback
    )

    # Check the selected answer and update the score and feedback.
    submit_answer.click(
        fn=submit_and_display,
        inputs=[
            quiz_index,
            quiz_radio,
            quiz_score,
            quiz_submitted
        ],
        outputs=[
            quiz_feedback,
            quiz_score,
            quiz_submitted,
            quiz_score_display
        ]
    )

    # Load the next question after the current one has been submitted.
    next_question.click(
        fn=next_quiz,
        inputs=[
            quiz_index,
            quiz_score,
            quiz_submitted
        ],
        outputs=[
            quiz_question_display,
            quiz_radio,
            quiz_feedback,
            quiz_index,
            quiz_score,
            quiz_submitted
        ]
    )

    # Restart the challenge from the first question.
    restart_challenge.click(
        fn=restart_quiz,
        inputs=[],
        outputs=[
            quiz_index,
            quiz_score,
            quiz_submitted,
            quiz_question_display,
            quiz_radio,
            quiz_feedback,
            quiz_score_display
        ]
    )

    # --------------------------------------------------------
    # THANK YOU SECTION
    # --------------------------------------------------------

    gr.HTML("""
    <style>
    .scholar-thanks {
        position: relative;
        isolation: isolate;
        overflow: hidden;
        width: 100%;
        box-sizing: border-box;
        min-height: 330px;
        margin: 38px auto 0;
        padding: 48px 24px 42px;
        border: 1px solid #D85B91;
        border-radius: 23px;
        background:
            radial-gradient(ellipse at 8% 10%, rgba(255,137,190,.30), transparent 38%),
            radial-gradient(ellipse at 95% 80%, rgba(255,105,169,.30), transparent 40%),
            linear-gradient(115deg,#74163F 0%,#59102F 48%,#941D53 100%);
        box-shadow: 0 14px 35px rgba(103,17,58,.20);
        display: flex;
        flex-direction: column;
        align-items: center;
        justify-content: center;
        text-align: center;
    }

    .scholar-thanks h2 {
        color: #FFF5F9 !important;
        font-family: Georgia, 'Times New Roman', serif !important;
        font-size: clamp(32px,4vw,46px) !important;
        font-weight: 700 !important;
        letter-spacing: 1px;
        margin: 0 0 17px !important;
    }

    .scholar-thanks .thanks-line {
        width: 110px;
        height: 3px;
        border-radius: 50%;
        background: linear-gradient(90deg,transparent,#F69BC1,transparent);
        margin: 0 auto 19px;
    }

    .scholar-thanks .thanks-message {
        max-width: 760px;
        color: #FCE8F0 !important;
        font-size: 15px;
        line-height: 1.8;
        margin: 0 0 24px !important;
    }

    .scholar-thanks .thanks-brand {
        color: #FFD0E3 !important;
        font-family: Georgia, 'Times New Roman', serif;
        font-size: 19px;
        font-weight: 800;
        letter-spacing: 3px;
        margin: 0 0 13px !important;
    }

    .scholar-thanks .thanks-details {
        color: #F9DCE8 !important;
        font-size: 13px;
        line-height: 1.9;
        margin: 0 !important;
    }

    .scholar-thanks .thanks-details strong {
        color: #FFFFFF !important;
    }

    .scholar-thanks .thanks-copyright {
        color: #FFD0E3 !important;
        font-size: 11px;
        letter-spacing: 1px;
        margin: 22px 0 0 !important;
    }

    .scholar-thanks .thanks-ornament {
        color: #FFD2E3;
        font-size: 21px;
        letter-spacing: 10px;
        margin-top: 20px;
    }

    .scholar-thanks .thanks-waves {
        position: absolute;
        z-index: -1;
        bottom: 0;
        left: 0;
        width: 100%;
        height: 105px;
        opacity: .75;
        pointer-events: none;
    }

    @media(max-width:650px) {
        .scholar-thanks {
            min-height: 300px;
            padding: 35px 17px;
        }
        .scholar-thanks .thanks-message {
            font-size: 13px;
        }
    }
    </style>

    <div class="scholar-thanks">
        <h2>Thank You!</h2>
        <div class="thanks-line"></div>

        <p class="thanks-message">
            Thank you for exploring ScholarSort and learning how Merge Sort
            can be applied to scholarship applicant ranking.
        </p>

        <p class="thanks-brand">SCHOLARSORT</p>

        <p class="thanks-details">
            <strong>CISC 121 Final Project</strong><br>
            Created by Sanya Shah | 20621675<br>
            Queen's University
        </p>

        <p class="thanks-copyright">© 2026 SCHOLARSORT</p>
        <div class="thanks-ornament">✧ ✦ ✧</div>

        <svg class="thanks-waves" viewBox="0 0 1400 150"
             preserveAspectRatio="none" xmlns="http://www.w3.org/2000/svg">
            <path d="M0 35 C220 100 270 150 520 115
                     S900 15 1100 65 S1300 125 1400 30
                     L1400 150 L0 150 Z"
                  fill="#D94D8B" opacity=".38"/>
            <path d="M0 80 C200 10 340 145 580 130
                     S920 65 1120 100 S1300 15 1400 65"
                  fill="none" stroke="#FFB5D2" stroke-width="2" opacity=".8"/>
            <path d="M0 110 C250 50 340 170 650 135
                     S1050 80 1400 110"
                  fill="none" stroke="#F78DB9" stroke-width="12" opacity=".35"/>
        </svg>
    </div>
    """)


# ============================================================
# 11. LAUNCH APPLICATION
# ============================================================

app.launch(
    share=True,
    theme=gr.themes.Base(
        primary_hue="pink",
        secondary_hue="rose",
        neutral_hue="rose"
    ),
    css=CSS,
    show_error=True
)
