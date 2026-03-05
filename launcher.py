"""
Elite Agentic Trading System - Launcher
Entry point for the restored modular architecture.
"""
import sys
import os

# Fix Unicode Encoding for emojis in standard windows terminals
if sys.platform.startswith('win'):
    sys.stdout.reconfigure(encoding='utf-8')
    sys.stderr.reconfigure(encoding='utf-8')

# Add project root and src to sys.path
root_dir = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, root_dir)

from src.main_loop import load_config

def banner():
    config = load_config()
    focused = config.get('v5_settings', {}).get('focused_symbols', [])
    print("=" * 60)
    print("      🚀  TRADING SYSTEM NEXT GEN (V6)  🚀")
    print("=" * 60)
    print(f"Project Home: {root_dir}")
    print(f"Active Pairs: {', '.join(focused)}")
    print("Mode: Strategy Evolution (New SMC Architecture)")
    print("-" * 60)

def start():
    banner()
    try:
        from src.main_loop import main
        main()
    except Exception as e:
        print(f"❌ CRITICAL FAILURE DURING BOOTSTRAP: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    try:
        start()
    except KeyboardInterrupt:
        print("\n👋 System shutdown by operator.")
