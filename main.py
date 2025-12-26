import subprocess
from fastapi import FastAPI, UploadFile, File
from fastapi.responses import JSONResponse
from pydantic import BaseModel
import ast
import uvicorn

app = FastAPI(
    title="🧠 Code Smell Detection Agent",
    description="Detects potential code smells such as deep nesting, long functions, and unused imports in Python code.",
    version="3.0.2"
)

# -------------------------------
# 1️⃣ File Upload Endpoint (/analyze)
# -------------------------------
@app.post("/analyze")
async def analyze_code(file: UploadFile = File(...)):
    try:
        contents = await file.read()
        code = contents.decode("utf-8")
        smells = analyze_code_logic(code)
        return JSONResponse({"report": smells})
    except Exception as e:
        return JSONResponse({"error": str(e)})

# -------------------------------
# 2️⃣ JSON Input Endpoint (/execute)
# -------------------------------
class CodeInput(BaseModel):
    code_snippet: str

@app.post("/execute")
async def analyze_code_json(data: CodeInput):
    try:
        code = data.code_snippet
        smells = analyze_code_logic(code)
        return JSONResponse({"report": smells})
    except Exception as e:
        return JSONResponse({"error": str(e)})

# -------------------------------
# 🔍 Core Detection Logic
# -------------------------------
def analyze_code_logic(code: str):
    smells = []
    try:
        tree = ast.parse(code)

        # 1️⃣ Long Function Detection
        for node in ast.walk(tree):
            if isinstance(node, ast.FunctionDef) and len(node.body) > 20:
                smells.append({
                    "type": "Long Function",
                    "name": node.name,
                    "suggestion": "Break this function into smaller, reusable functions."
                })

        # 2️⃣ Deep Nesting Detection
        for node in ast.walk(tree):
            if isinstance(node, ast.For):
                for child in ast.iter_child_nodes(node):
                    if isinstance(child, ast.For):
                        smells.append({
                            "type": "Deep Nesting",
                            "suggestion": "Avoid nested loops; consider refactoring the logic."
                        })
                        break

        # 3️⃣ Unused Import Detection
        imports = [n.names[0].name for n in ast.walk(tree) if isinstance(n, ast.Import)]
        used_names = {n.id for n in ast.walk(tree) if isinstance(n, ast.Name)}
        unused_imports = [imp for imp in imports if imp not in used_names]

        if unused_imports:
            smells.append({
                "type": "Unused Imports",
                "imports": unused_imports,
                "suggestion": f"Remove unused imports: {', '.join(unused_imports)}."
            })

        # ✅ Clean Code (same wording for all)
        if not smells:
            smells.append({
                "type": "Clean Code",
                "suggestion": "No code smells detected!"
            })

        return smells

    except SyntaxError as e:
        return [{"error": f"Syntax Error: {str(e)}"}]
    except Exception as e:
        return [{"error": f"Unexpected error: {str(e)}"}]

# -------------------------------
# 3️⃣ Home Endpoint
# -------------------------------
@app.get("/")
def home():
    return {"message": "✅ Code Smell Detection Agent is running successfully!"}

# -------------------------------
# 4️⃣ Streamlit Launcher
# -------------------------------
if __name__ == "__main__":
    subprocess.Popen(["streamlit", "run", "app.py", "--server.port", "8501"])
    uvicorn.run(app, host="0.0.0.0", port=8000)
