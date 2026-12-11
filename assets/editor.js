
(() => {
    function setupEditor() {
        const editor = document.getElementById("code-editor");

        if (!editor || editor.dataset.smartEditor === "true") return;

        editor.dataset.smartEditor = "true";

        const pairs = {
            "(": ")",
            "[": "]",
            "{": "}",
            '"': '"',
            "'": "'",
            "`": "`"
        };

        function update(value, start, end = start) {
            const setter = Object.getOwnPropertyDescriptor(
                HTMLTextAreaElement.prototype,
                "value"
            ).set;

            setter.call(editor, value);
            editor.dispatchEvent(new Event("input", { bubbles: true }));

            editor.setSelectionRange(start, end);
        }

        editor.addEventListener("keydown", (event) => {
            const start = editor.selectionStart;
            const end = editor.selectionEnd;
            const value = editor.value;
            const selected = value.slice(start, end);

            // Auto-close brackets and quotes
            if (pairs[event.key] && !event.ctrlKey && !event.altKey && !event.metaKey) {
                event.preventDefault();

                const closing = pairs[event.key];

                if (selected) {
                    update(
                        value.slice(0, start) + event.key + selected + closing + value.slice(end),
                        start + 1,
                        end + 1
                    );
                } else {
                    update(
                        value.slice(0, start) + event.key + closing + value.slice(end),
                        start + 1
                    );
                }

                return;
            }

            // Skip existing closing characters
            if ([")", "]", "}", "'", '"', "`"].includes(event.key)) {
                if (value[start] === event.key && start === end) {
                    event.preventDefault();
                    editor.setSelectionRange(start + 1, start + 1);
                }
                return;
            }

            // Delete matching bracket pairs
            if (event.key === "Backspace" && start === end && start > 0) {
                const previous = value[start - 1];

                if (pairs[previous] === value[start]) {
                    event.preventDefault();
                    update(value.slice(0, start - 1) + value.slice(start + 1), start - 1);
                }
                return;
            }

            // Tab indentation
            if (event.key === "Tab") {
                event.preventDefault();

                if (!selected) {
                    update(value.slice(0, start) + "    " + value.slice(end), start + 4);
                } else {
                    const lines = selected.split("\n");
                    const adjusted = lines.map(line =>
                        event.shiftKey
                            ? line.replace(/^ {1,4}/, "")
                            : "    " + line
                    ).join("\n");

                    update(
                        value.slice(0, start) + adjusted + value.slice(end),
                        start,
                        start + adjusted.length
                    );
                }
                return;
            }

            // Smart Enter indentation
            if (event.key === "Enter" && !event.shiftKey) {
                const before = value.slice(0, start);
                const line = before.split("\n").pop();
                const indentation = line.match(/^\s*/)[0];

                const extraIndent = /:\s*$|[{[]\s*$/.test(line) ? "    " : "";

                event.preventDefault();

                const insertion = "\n" + indentation + extraIndent;

                update(
                    value.slice(0, start) + insertion + value.slice(end),
                    start + insertion.length
                );
            }
        });
    }

    setupEditor();

    new MutationObserver(setupEditor).observe(document.body, {
        childList: true,
        subtree: true
    });
})();
