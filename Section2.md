# Section 2:  Using CoCalc and Installing on Your Own Machine

While working in the SageMathCell has the advantage of being extremely simple, the limitation is that it is difficult to save your work.  Additionally, it is not convenient for writing more than a few lines of code.  If your project becomes more complex or you want to save work to be be able to come back to it later, using CoCalc or doing a personal install are two ways to achieve this.

## Cocalc

According to Wikipedia, CoCalc (Collaborative Calculation in the Cloud, formerly known as SageMathCloud) is a web-based cloud computing and course management platform for computational mathematics, research, and education. Developed by SageMath, Inc., it lets users run code, write documents, and collaborate directly inside a web browser without local software installation.  While there are different tiers of the product, there is a free tier that allows you to do a fair amount of stuff for free.

To get started in CoCalc, go to [https://cocalc.ai/](https://cocalc.ai/), sign-in/create an account, and click "Open CoCalc".  Then, to the left click on "New Project".  This opens a window, name the project and then click on "More Options" at the bottom.  Here, you choose the technologies you want connected to this project.  To use SageMath, choose the most recent stable version of SageMath.  Then, click on "Create and Open".  Then, click on "Jupyter/Notebook" and name your new notebook.  Once you've created a notebook, your screen will look something like this:

<p align="center">
  <img src="./Images/Section2Images/Section2_CocalcScreen.png" alt="Image of Cocalc Screen with file open." width="450">
</p>

To the left, you can see two recent projects and the green dot indicates that the user is currently in TestProject.  Just to the right of that vertical menu bar is another vertical menu bar that allows a user to interact with the project.  TThere are at least two options that you will find useful there.  The first is "New File", which is pretty self-explanatory.  The second is "Settings".  If you click on that, your screen will look something like what you see below:

<p align="center">
  <img src="./Images/Section2Images/Section2_settingsScreenshot.png" alt="Image of Cocalc Screen with file open." width="450">
</p>

In the menu-bar on the right towards the top (colored green or possibly red), you will see that the project is running (green) or not running (red).  A running project indicates that you are connected to some server running SageMath and therefore can execute SageMath commands.  By default, your project will start out connected to a server, but after a certain amount of inactivity or if you close your project, it will disconnect the server.  If this happens, you can come here to start your project (i.e. reconnect) by clicking on "start".

You can get back to your file by clicking on the filename at the top or by clicking on the Home button and then clicking on your file.  Back in your Sage worksheet, you can test that you are connected by typing a SageMath command into the window and then hitting Shift+Enter.  For example, if you type "3 + 5 + <shift> + <enter>", SageMath should output "8".  If it does not, double check that you are connected.  Be aware that the first calculation may be a bit slow, so a little patience is merited.

If you've made it this far, you know enough to start exploring CoCalc on your own.

## Installing on Your Own Machine

While CoCalc may seem a little complicated at first, once you are familiar it is relatively straightforward.  A downside to CoCalc is that it requires that you are connected to the internet, which might not always be possible.  Another option is to install SageMath on your own machine.  How you install is dependent upon your operating system, and the process is a bit more daunting than getting started in CoCalc, but if you are interested in doing a personal install, you can find directions at the [Sage Installation Guide](https://doc.sagemath.org/html/en/installation/index.html).
