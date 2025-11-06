# run_project.py - Complete project runner
import os
import sys
import subprocess
import time

def check_installation():
    """Check if all required packages are installed"""
    print("🔍 Checking package installation...")
    
    required_packages = [
        'pandas', 'numpy', 'sklearn', 'matplotlib', 
        'seaborn', 'streamlit', 'plotly', 'joblib', 
        'faker', 'nltk', 'textblob'
    ]
    
    missing_packages = []
    for package in required_packages:
        try:
            if package == 'sklearn':
                __import__('sklearn')
            else:
                __import__(package)
            print(f"✅ {package}")
        except ImportError:
            missing_packages.append(package)
            print(f"❌ {package}")
    
    if missing_packages:
        print(f"\n❌ Missing packages: {missing_packages}")
        print("Please run: pip install -r requirements.txt")
        return False
    
    print("\n🎉 All packages installed successfully!")
    return True

def install_requirements():
    """Install required packages"""
    print("📦 Installing requirements...")
    try:
        subprocess.check_call([sys.executable, "-m", "pip", "install", "-r", "requirements.txt"])
        print("✅ Requirements installed successfully!")
        return True
    except subprocess.CalledProcessError:
        print("❌ Failed to install requirements")
        return False

def download_nltk_data():
    """Download required NLTK data"""
    print("📥 Downloading NLTK data...")
    try:
        import nltk
        nltk.download('vader_lexicon', quiet=True)
        nltk.download('punkt', quiet=True)
        print("✅ NLTK data downloaded!")
    except Exception as e:
        print(f"❌ NLTK download failed: {e}")

def run_step(step_name, script_name):
    """Run a specific step of the project"""
    print(f"\n{'='*50}")
    print(f"🚀 RUNNING: {step_name}")
    print(f"{'='*50}")
    
    try:
        if script_name.endswith('.py'):
            result = subprocess.run([sys.executable, script_name], check=True)
        else:
            result = subprocess.run([sys.executable, "-m", "streamlit", "run", script_name], check=True)
        
        if result.returncode == 0:
            print(f"✅ {step_name} completed successfully!")
            return True
        else:
            print(f"❌ {step_name} failed!")
            return False
            
    except Exception as e:
        print(f"❌ Error in {step_name}: {e}")
        return False

def main():
    """Main project runner"""
    print("🏦 AI Credit Advisor - Project Runner")
    print("This will set up and run the complete project step by step\n")
    
    # Step 0: Check installation
    if not check_installation():
        print("\nInstalling missing packages...")
        if not install_requirements():
            return
    
    # Step 1: Download NLTK data
    download_nltk_data()
    
    # Step 2: Generate data
    if not run_step("Data Generation", "data_generator.py"):
        return
    
    # Step 3: Feature engineering
    if not run_step("Feature Engineering", "feature_engineer.py"):
        return
    
    # Step 4: Model training
    if not run_step("Model Training", "model_trainer.py"):
        return
    
    # Step 5: Launch app
    print(f"\n{'='*50}")
    print("🎯 LAUNCHING WEB APPLICATION")
    print(f"{'='*50}")
    print("The Streamlit app will open in your browser...")
    print("If it doesn't open automatically, visit: http://localhost:8501")
    print("Press Ctrl+C in this terminal to stop the application")
    
    time.sleep(2)
    run_step("Web Application", "app.py")

if __name__ == "__main__":
    main()