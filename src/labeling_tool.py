
import pandas as pd
import ipywidgets as w

from pathlib import Path
from IPython.display import display


def label_sessions(data, output_file):

    data = data.copy().reset_index(drop=True)
    data["session_id"] = data["session_id"].astype(str)

    assert data["session_id"].is_unique

    output_file = Path(output_file)
    output_file.parent.mkdir(parents=True, exist_ok=True)

    behaviors = {
        "learning": "Learning",
        "verification": "Verification",
        "guided": "Guided problem-solving",
        "direct_answer": "Direct answer",
        "delegation": "Delegation",
        "critical": "Critical interaction"
    }

    columns = [
        "session_id", "eligible",
        *behaviors.keys(),
        "later_delegation"
    ]

    if output_file.exists():
        saved = pd.read_csv(
            output_file,
            dtype={"session_id": str}
        )
    else:
        saved = pd.DataFrame(columns=columns)

    progress = w.HTML()
    status = w.Label()

    transcript = w.Textarea(
        disabled=True,
        layout=w.Layout(width="100%", height="260px")
    )

    eligibility = w.ToggleButtons(
        options=[
            ("Select", -1),
            ("Research", 1),
            ("Non-research", 0),
            ("Uncertain", 2)
        ],
        value=-1
    )

    controls = {}

    for key in behaviors:
        options = [
            ("No", 0),
            ("Yes", 1),
            ("Uncertain", 2)
        ]

        if key == "critical":
            options.append(("N/A", -1))

        controls[key] = w.ToggleButtons(
            options=options,
            value=0
        )

    later = w.ToggleButtons(
        options=[
            ("Select / N/A", -1),
            ("No", 0),
            ("Yes", 1),
            ("Uncertain", 2)
        ],
        value=-1
    )

    reviewed = w.Checkbox(
        description="I have reviewed all labels.",
        value=False
    )

    save = w.Button(
        description="Save & Next",
        button_style="success"
    )

    current = None

    def next_record():

        nonlocal current

        remaining = data[
            ~data["session_id"].isin(saved["session_id"])
        ]

        progress.value = (
            f"<b>Completed: {len(data)-len(remaining)} "
            f"/ {len(data)}</b>"
        )

        if remaining.empty:
            current = None
            transcript.value = "All records completed."
            save.disabled = True
            return

        current = remaining.iloc[0]

        transcript.value = str(current["transcript"])
        eligibility.value = -1
        later.value = -1
        reviewed.value = False

        for control in controls.values():
            control.value = 0
            control.disabled = False

        if not current["answered"]:
            controls["critical"].value = -1
            controls["critical"].disabled = True

        later.disabled = bool(current["user_message_count"] < 2)

    def save_record(button):

        nonlocal saved

        if current is None:
            return

        if eligibility.value == -1:
            status.value = "Select research eligibility."
            return

        if not reviewed.value:
            status.value = "Confirm that all labels are reviewed."
            return

        if current["user_message_count"] >= 2 and later.value == -1:
            status.value = "Select later delegation."
            return

        if current["answered"] and controls["critical"].value == -1:
            status.value = "Select a critical interaction label."
            return

        if later.value == 1 and controls["delegation"].value != 1:
            status.value = "Later delegation requires delegation = Yes."
            return

        record = {
            "session_id": current["session_id"],
            "eligible": eligibility.value,
            **{key: control.value for key, control in controls.items()},
            "later_delegation": later.value
        }

        updated = pd.concat(
            [saved, pd.DataFrame([record])],
            ignore_index=True
        )

        temp = output_file.with_suffix(".tmp")

        updated.to_csv(temp, index=False)
        temp.replace(output_file)

        saved = updated

        status.value = "Saved successfully."
        next_record()

    save.on_click(save_record)

    rows = [
        w.HBox([
            w.Label(name, layout=w.Layout(width="200px")),
            controls[key]
        ])
        for key, name in behaviors.items()
    ]

    next_record()

    display(w.VBox([
        progress,
        transcript,
        w.HTML("<b>Research eligibility</b>"),
        eligibility,
        w.HTML("<b>Behavioral labels</b>"),
        *rows,
        w.HTML("<b>Delegation in later user messages</b>"),
        later,
        reviewed,
        save,
        status
    ]))
