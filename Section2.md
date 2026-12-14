# Section 2:  Using CoCalc and Installing on Your Own Machine

While working in the SageMathCell has the advantage of being extremely simple, the limitation is that it is difficult to save your work.  Additionally, it is not convenient for writing more than a few lines of code.  If your project becomes more complex or you want to save work to be able to come back to it later, using CoCalc or doing a personal install are two ways to achieve this.

## CoCalc

According to Wikipedia, CoCalc (Collaborative Calculation in the Cloud, formerly known as SageMathCloud) is a web-based cloud computing and course management platform for computational mathematics, research, and education. Developed by SageMath, Inc., it lets users run code, write documents, and collaborate directly inside a web browser without local software installation.  While there are different tiers of the product, there is a free tier that lets you do quite a lot.

To get started in CoCalc, go to [https://cocalc.ai/](https://cocalc.ai/), sign-in/create an account, and click "Open CoCalc".  Then, to the left click on "New Project".  This opens a window.  Name the project and then click on "More Options" at the bottom.  Here, you choose the technologies you want connected to this project.  To use SageMath, choose the most recent stable version of SageMath.  Then, click on "Create and Open".  Then, click on "Jupyter/Notebook" and name your new notebook.  Once you've created a notebook, your screen will look something like this:

<p align="center">
  <img src="./Images/Section2Images/Section2_CocalcScreen.png" alt="Image of CoCalc Screen with file open." width="550">
</p>

To the left, you can see two recent projects and the green dot indicates that the user is currently in TestProject.  Just to the right of that vertical menu bar is another vertical menu bar that allows a user to interact with the project.  There are at least two options that you will find useful there.  The first is "New File", which is pretty self-explanatory.  The second is "Settings".  If you click on that, your screen will look something like what you see below:

<p align="center">
  <img src="./Images/Section2Images/Section2_settingsScreenshot.png" alt="Image of CoCalc Screen with file open." width="550">
</p>

In the menu-bar on the right towards the top (colored green or possibly red), you will see that the project is running (green) or not running (red).  A running project indicates that you are connected to some server running SageMath and therefore can execute SageMath commands.  By default, your project will start out connected to a server, but after a certain amount of inactivity or if you close your project, it will disconnect the server.  If this happens, you can come here to start your project (i.e. reconnect) by clicking on "start".

You can get back to your file by clicking on the filename at the top or by clicking on the Home button and then clicking on your file.  Back in your Sage worksheet, you can test that you are connected by typing a SageMath command into the window and then hitting Shift+Enter.  For example, if you type `3 + 5` and press **Shift+Enter**, SageMath should output "8".  If it does not, double check that you are connected.  Be aware that the first calculation may be a bit slow, so a little patience is merited.

If you've made it this far, you know enough to start exploring CoCalc on your own.

## Installing on Your Own Machine

While CoCalc may seem a little complicated at first, once you are familiar with it, it is relatively straightforward.  A downside to CoCalc is that it requires that you are connected to the internet, which might not always be possible.  Another option is to install SageMath on your own machine.  How you install is dependent upon your operating system, and the process is a bit more daunting than getting started in CoCalc, but if you are interested in doing a personal install, you can find directions at the [Sage Installation Guide](https://doc.sagemath.org/html/en/installation/index.html). Because the specific directions depend upon your set-up and how you want to access SageMath, there are countless ways to set it up.  To keep it simple, I will explain the set-up I used on my computer.  But, let it be known that I tended to use CoCalc due to the fact that it was indeed simpler.

### WSL Set-Up on Windows 11 Machine, Jupyter Notebook in VS Code, Running VS Code *inside* WSL

#### 1.  Enable WSL on Your Machine
1.  Enable Windows Subsystem for Linux (WSL) and install Ubuntu as described on the following page (https://doc.sagemath.org/html/en/installation/index.html#).

#### 2. Connect VS Code to WSL
1. In VS Code, install the **WSL** extension (Microsoft) if you don't have it.
2. Press `Ctrl+Shift+P` and run **WSL: Open Folder in WSL…** (or **WSL: Connect to WSL**). Pick or create a project folder, such as `~/sage-projects`.
3. The bottom-left corner of the window should now show **WSL: `<distro>`**.
4. Open the Extensions panel. The **Jupyter** and **Python** extensions need to be installed in WSL too. Click **Install in WSL: `<distro>`** on each one.

#### 3. Create a Notebook
- Press `Ctrl+Shift+P` and run **Create: New Jupyter Notebook**. Or create a file named `test.ipynb` in the Explorer and open it.
- Save it into your WSL project folder.

#### 4. Select the Sage kernel
Click **Select Kernel** at the top right of the notebook, then **Jupyter Kernel…**. Look for **SageMath x.y**. If it appears, choose it and skip to step 5.

#### 5. If Sage Isn't Listed
Check how you installed Sage. In a WSL terminal (the VS Code terminal works), run:

```bash
jupyter kernelspec list
sage -c "print(version())"
```

- **Installed with conda/mamba** (e.g. `mamba create -n sage sage`): choose **Python Environments…** as the kernel source and pick the `sage` environment. If it complains about `ipykernel`, run `mamba install -n sage ipykernel`. To register it as a named kernel, run:
  ```bash
  conda activate sage
  jupyter kernelspec install --user "$CONDA_PREFIX/share/jupyter/kernels/sagemath"
  ```
- **Installed with apt** (`sudo apt install sagemath`): the kernel is usually registered already, though the apt version may be old. If it isn't, register it manually:
  ```bash
  jupyter kernelspec install --user $(sage -c "from sage.env import SAGE_VENV; print(SAGE_VENV)")/share/jupyter/kernels/sagemath
  ```
  The exact path varies by version. `sage -sh -c "jupyter kernelspec list"` shows the kernels Sage knows about.
- **Alternative (always works):** in a WSL terminal, run `sage -n jupyter --no-browser`. Copy the `http://localhost:8888/...token=...` URL it prints. In VS Code, choose **Select Kernel → Existing Jupyter Server… → Enter the URL**, paste it, and pick the Sage kernel.

After registering a kernel, reload the window (**Developer: Reload Window**) so it shows up.

#### 6. Test It
In a cell, run `Shift+Enter`:

```python
version()
```

```python
x = var('x')
integrate(sin(x)**2, x)
```

#### 7. LaTeX Display

Finally, one issue I had was that in VS Code, SageMath was not displaying formatted LaTeX.  To test, try typing `show( integrate(x^2,x,1,3,hold=True))`.  If your output shows formatted math, you may ignore the rest of this section.  If instead, you are seeing text wrapped in `\(...\)`, Sage is outputting the math in LaTeX, expecting MathJax to render it, but VS Code's HTML renderer doesn't run MathJax and so you are seeing the raw LaTeX.  To change which format VS Code prefers, you will change the `notebook.displayOrder` setting.

**Steps:**
1. Press `Ctrl+Shift+P`, choose **Preferences: Open User Settings (JSON)**.
2. Add this line inside the outer `{ }`:

```json
"notebook.displayOrder": ["text/latex", "image/png", "image/svg+xml", "text/html", "text/plain"],
```

3. Reload the window (`Ctrl+Shift+P` → **Developer: Reload Window**) and run the cell again.

From then on, any output that includes a `text/latex` version renders as math by default. Outputs that don't include one (plots, plain text) still fall back to the other formats in the list. Image formats are listed ahead of HTML so Sage plots keep showing as pictures.

If you only want this setting for this one project, put the same line in `.vscode/settings.json` in that folder instead of your user settings.

<!-- NAV START -->

---

[← Previous: SageCell Basics](Section1.md) | [Contents](index.md) | [Next: Graphing →](Section3.md)

<!-- NAV END -->
