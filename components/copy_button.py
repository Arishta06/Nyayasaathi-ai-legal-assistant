import streamlit.components.v1 as components
def copy_button(text):

    html = f"""
    <textarea id="copyText" style="display:none;">{text}</textarea>

    <button onclick="copyText()"
    style="
        background:#2563eb;
        color:white;
        padding:10px 18px;
        border:none;
        border-radius:8px;
        cursor:pointer;
        font-size:16px;
    ">
        📋 Copy Response
    </button>

    <script>
    function copyText() {{
        var copy = document.getElementById("copyText");
        copy.style.display = "block";
        copy.select();
        copy.setSelectionRange(0, 99999);
        navigator.clipboard.writeText(copy.value);
        copy.style.display = "none";
        alert("Response Copied!");
    }}
    </script>
    """

    components.html(html, height=60)