import calendar
from datetime import datetime, date

def generate_calendar_dashboard(tasks, events, vacant, syllabus, exams, grades, ui_state=None):
    """
    Generates an A2UI compliant JSON payload for a Google Calendar-like dashboard.
    """
    if ui_state is None:
        ui_state = {}

    selected_month_str = ui_state.get("month_select", "06")
    selected_year_str = ui_state.get("year_select", "2026")
    selected_decade = ui_state.get("decade_select", "2020s")
    view_mode = ui_state.get("view_mode", "week")
    show_syllabus = ui_state.get("show_syllabus", "false")
    study_mode = ui_state.get("study_mode", "false")
    
    month = int(selected_month_str)
    year = int(selected_year_str)

    days_of_week = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]
    dow_components = [
        {"id": f"dow_{d}", "component": "Text", "text": d, "variant": "h3"} for d in days_of_week
    ]

    grid_cells = []
    cell_children_components = []
    
    cal_weeks = calendar.monthcalendar(year, month)
    if view_mode == "week":
        # Just grab the first non-empty week or the first week for simplicity
        cal_weeks = [cal_weeks[1] if 0 in cal_weeks[0] and len(cal_weeks) > 1 else cal_weeks[0]]
    
    cell_idx = 1
    for week in cal_weeks:
        for day_number in week:
            if day_number == 0:
                grid_cells.append({
                    "id": f"cell_{cell_idx}",
                    "component": "Card",
                    "children": []
                })
            else:
                date_str = f"{year}-{month:02d}-{day_number:02d}"
                day_events = [e for e in events if str(e.get("start_time", "")).startswith(date_str)]
                day_tasks = [t for t in tasks if str(t.get("date", "")) == date_str]
                
                children_ids = [f"day_label_{cell_idx}"]
                cell_children_components.append({"id": f"day_label_{cell_idx}", "component": "Text", "text": str(day_number), "variant": "p"})
                
                subject_tag = None
                for e in day_events:
                    e_id = f"cell_ev_{e['id']}"
                    children_ids.append(e_id)
                    cell_children_components.append({"id": e_id, "component": "Text", "text": f"📝 {e['title']} - {e.get('classroom', 'TBD')}"})
                    if "MATH" in e['title'].upper():
                        subject_tag = "math"
                    elif "CS" in e['title'].upper():
                        subject_tag = "cs"
                    elif "PHYS" in e['title'].upper():
                        subject_tag = "physics"
                    
                for t in day_tasks:
                    t_id = f"cell_task_{t['id']}"
                    children_ids.append(t_id)
                    cell_children_components.append({"id": t_id, "component": "Text", "text": f"✅ {t['title']}"})
                
                cell_data = {
                    "id": f"cell_{cell_idx}",
                    "component": "Card",
                    "children": children_ids
                }
                if subject_tag:
                    cell_data["subjectTag"] = subject_tag
                grid_cells.append(cell_data)
            cell_idx += 1

    import datetime
    current_hour = datetime.datetime.now().hour
    if current_hour < 12:
        greeting_text = "Good morning, Atharv 👋"
    elif current_hour < 18:
        greeting_text = "Good afternoon, Atharv ☀️"
    else:
        greeting_text = "Good evening, Atharv 🌙"

    # Simplified year selection
    year_options = [{"value": str(y), "label": str(y)} for y in range(2026, 2028)]

    view_btn_label = "View Full Month" if view_mode == "week" else "View Current Week"
    syllabus_btn_label = "Hide Syllabus" if show_syllabus == "true" else "Check Syllabus"
    study_btn_label = "Exit Study Mode" if study_mode == "true" else "Enter Study Mode"

    sidebar_components = [
        {"id": "sidebar_col", "component": "Column", "children": ["greeting", "grades_card", "controls_card", "todo_card"]},
        {"id": "greeting", "component": "Text", "text": greeting_text, "variant": "h2"},
        {"id": "controls_card", "component": "Card", "children": ["study_toggle_btn", "view_toggle_btn", "syl_toggle_btn", "year_select", "month_select", "new_event_date", "new_event_input", "add_event_btn"]},
        {"id": "study_toggle_btn", "component": "Button", "child": "study_toggle_lbl", "action": {"event": {"name": "toggle_study"}}},
        {"id": "study_toggle_lbl", "component": "Text", "text": study_btn_label},
        {"id": "view_toggle_btn", "component": "Button", "child": "view_toggle_lbl", "action": {"event": {"name": "toggle_view"}}},
        {"id": "view_toggle_lbl", "component": "Text", "text": view_btn_label},
        {"id": "syl_toggle_btn", "component": "Button", "child": "syl_toggle_lbl", "action": {"event": {"name": "toggle_syllabus"}}},
        {"id": "syl_toggle_lbl", "component": "Text", "text": syllabus_btn_label},
        {"id": "year_select", "component": "Select", "defaultValue": selected_year_str, "action": {"event": {"name": "refresh"}}, "options": year_options},
        {"id": "month_select", "component": "Select", "defaultValue": selected_month_str, "action": {"event": {"name": "refresh"}}, "options": [
            {"value": "01", "label": "January"},
            {"value": "02", "label": "February"},
            {"value": "03", "label": "March"},
            {"value": "04", "label": "April"},
            {"value": "05", "label": "May"},
            {"value": "06", "label": "June"},
            {"value": "07", "label": "July"},
            {"value": "08", "label": "August"},
            {"value": "09", "label": "September"},
            {"value": "10", "label": "October"},
            {"value": "11", "label": "November"},
            {"value": "12", "label": "December"}
        ]},
        {"id": "new_event_date", "component": "TextField", "placeholder": "DD (e.g. 15)"},
        {"id": "new_event_input", "component": "TextField", "placeholder": "Lecture title..."},
        {"id": "add_event_btn", "component": "Button", "child": "add_event_label", "action": {"event": {"name": "add_event"}}},
        {"id": "add_event_label", "component": "Text", "text": "Add Lecture"}
    ]

    exams_components = [
        {"id": "exams_card", "component": "Card", "children": ["exams_title"]},
        {"id": "exams_title", "component": "Text", "text": "Upcoming Exams", "variant": "h3"}
    ]
    
    today = datetime.date.today()
    for i, ex in enumerate(exams):
        ex_date = datetime.datetime.strptime(ex['exam_date'], "%Y-%m-%d").date()
        days_left = (ex_date - today).days
        eid = f"exam_{i}"
        exams_components.append({"id": eid, "component": "Text", "text": f"🚨 {ex['subject']} in {days_left} days!"})
        exams_components[0]["children"].append(eid)
        
    components_to_add = []
    components_to_add.extend(exams_components)

    total_credits = sum([g['credits'] for g in grades]) if grades else 0
    total_points = sum([g['credits'] * g['grade_point'] for g in grades]) if grades else 0
    gpa = (total_points / total_credits) if total_credits > 0 else 0.0

    grades_components = [
        {"id": "grades_card", "component": "Card", "children": ["grades_title", "grades_gpa", "new_grade_subject", "new_grade_credits", "new_grade_points", "add_grade_btn"]},
        {"id": "grades_title", "component": "Text", "text": "Academic Progress", "variant": "h3"},
        {"id": "grades_gpa", "component": "Text", "text": f"Current CGPA: {gpa:.2f} / 10.0"},
        {"id": "new_grade_subject", "component": "TextField", "placeholder": "Subject (e.g. CS101)"},
        {"id": "new_grade_credits", "component": "TextField", "placeholder": "Credits (e.g. 4)"},
        {"id": "new_grade_points", "component": "TextField", "placeholder": "Grade Point (e.g. 9.5)"},
        {"id": "add_grade_btn", "component": "Button", "child": "add_grade_label", "action": {"event": {"name": "add_grade"}}},
        {"id": "add_grade_label", "component": "Text", "text": "Add Grade"}
    ]
    components_to_add.extend(grades_components)

    todo_components = [
        {"id": "todo_card", "component": "Card", "children": ["todo_title"]},
        {"id": "todo_title", "component": "Text", "text": "Assignments & To-Do", "variant": "h3"}
    ]
    
    for i, task in enumerate(tasks):
        if 'title' not in task:
            continue
        if task.get("status") == "completed":
            continue
            
        tid = f"todo_{task['id']}"
        status_icon = "⬜"
        css_class = "task-pending"
        todo_components.append({"id": tid, "component": "Button", "cssClass": css_class, "child": f"todo_lbl_{task['id']}", "action": {"event": {"name": "toggle_task", "id": task['id']}}})
        todo_components.append({"id": f"todo_lbl_{task['id']}", "component": "Text", "text": f"{status_icon} {task['title']}"})
        todo_components[0]["children"].append(tid)

    components_to_add.extend(todo_components)

    if study_mode == "true":
        study_components = [
            {"id": "root", "component": "Column", "children": ["study_timer"]},
            {"id": "study_timer", "component": "StudyTimer", "action": {"event": {"name": "toggle_study"}}}
        ]
        return {
            "version": "v0.9",
            "updateComponents": {
                "surfaceId": "main",
                "components": study_components
            }
        }

    vacant_components = [
        {"id": "vacant_section", "component": "Column", "children": ["vacant_title", "vacant_list"]},
        {"id": "vacant_title", "component": "Text", "text": f"Vacant Classrooms for Self Study ({selected_month_str}/{selected_year_str})", "variant": "h2"},
        {"id": "vacant_list", "component": "Grid", "columns": 3, "children": []}
    ]
    
    vacant_list_children = []
    for i, v in enumerate(vacant):
        vid = f"vacant_{i}"
        vacant_list_children.append(vid)
        vacant_components.append({
            "id": vid, "component": "Card", "children": [f"vacant_text_{i}"]
        })
        vacant_components.append({
            "id": f"vacant_text_{i}", "component": "Text", "text": f"🏫 {v['classroom']}"
        })
        
    vacant_components[2]["children"] = vacant_list_children
    
    syllabus_components = []
    if show_syllabus == "true":
        syllabus_components.append({"id": "syl_section", "component": "Column", "children": ["syl_title", "syl_list"]})
        syllabus_components.append({"id": "syl_title", "component": "Text", "text": "Active Syllabus", "variant": "h2"})
        syllabus_components.append({"id": "syl_list", "component": "Grid", "columns": 2, "children": []})
        syl_list_children = []
        for i, s in enumerate(syllabus):
            sid = f"syl_{i}"
            syl_list_children.append(sid)
            syllabus_components.append({"id": sid, "component": "Card", "children": [f"syl_h_{i}", f"syl_c_{i}"]})
            syllabus_components.append({"id": f"syl_h_{i}", "component": "Text", "text": f"📚 {s['subject']}", "variant": "h3"})
            syllabus_components.append({"id": f"syl_c_{i}", "component": "Text", "text": s['content']})
        syllabus_components[2]["children"] = syl_list_children

    main_children = ["main_top_row", "calendar_grid"]
    if show_syllabus == "true":
        main_children.append("syl_section")
    main_children.append("vacant_section")

    components = [
        {"id": "root", "component": "SidebarLayout", "sidebar": "sidebar_col", "main": "main_col"},
        {"id": "main_col", "component": "Column", "children": main_children},
        {"id": "main_top_row", "component": "Row", "justifyContent": "space-between", "children": ["header", "exams_card"]},
        {"id": "header", "component": "Text", "text": "COEP Timetable", "variant": "h1"},
        {"id": "calendar_grid", "component": "Grid", "columns": 7, "children": [d["id"] for d in dow_components] + [c["id"] for c in grid_cells]}
    ]

    components.extend(dow_components)
    components.extend(grid_cells)
    components.extend(cell_children_components)
    components.extend(sidebar_components)
    components.extend(vacant_components)
    components.extend(syllabus_components)
    components.extend(components_to_add)

    return {
        "version": "v0.9",
        "updateComponents": {
            "surfaceId": "main",
            "components": components
        }
    }
