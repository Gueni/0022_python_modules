"""
Threading in Python - Fixed Version
-----------------------------------
This is the corrected version of the threading demonstration that fixes the
NameError issues and improves the overall implementation.

Key fixes:
1. Correct variable scope handling with nonlocal/global declarations
2. Proper thread safety demonstrations
3. Enhanced error handling
4. Better output formatting
"""

import time
import threading
from typing import List, Optional
import logging

# Configure logging for cleaner output
logging.basicConfig(level=logging.INFO, format='%(message)s')
logger = logging.getLogger(__name__)


class ThreadingDemonstration:
    """
    A comprehensive class demonstrating various threading concepts in Python.
    """
    
    def __init__(self):
        """Initialize the demonstration with default values."""
        self.shared_list: List[int] = []
        self.shared_counter: int = 0
        self.time1: float = 0.2
        self.time2: float = 0.2
        self.lock = threading.Lock()
    
    def count_1(self, n: int) -> None:
        """
        First counting function that appends numbers to the shared list.
        
        Args:
            n: Number of iterations to count up to
        """
        logger.info(f"Thread-1 started: Counting from 1 to {n}")
        for i in range(1, n + 1):
            self.shared_list.append(i)
            logger.info(f"Thread-1 appended: {i}")
            time.sleep(self.time1)
        logger.info("Thread-1 finished")
    
    def count_2(self, n: int) -> None:
        """
        Second counting function that appends numbers to the shared list.
        
        Args:
            n: Number of iterations to count up to
        """
        logger.info(f"Thread-2 started: Counting from 1 to {n}")
        for i in range(1, n + 1):
            self.shared_list.append(i)
            logger.info(f"Thread-2 appended: {i}")
            time.sleep(self.time2)
        logger.info("Thread-2 finished")
    
    def demonstrate_basic_threading(self) -> None:
        """
        Demonstrate basic threading with two concurrent threads.
        """
        print("\n" + "="*70)
        print("BASIC THREADING DEMONSTRATION")
        print("="*70)
        
        # Reset for clean demonstration
        self.shared_list = []
        self.time1 = 0.2
        self.time2 = 0.2
        
        print(f"Starting with empty list: {self.shared_list}")
        print(f"Thread-1 delay: {self.time1}s, Thread-2 delay: {self.time2}s")
        print("-"*70)
        
        # Create threads
        print("\nCreating threads...")
        thread_1 = threading.Thread(target=self.count_1, args=(5,), name="Counter-1")
        thread_2 = threading.Thread(target=self.count_2, args=(5,), name="Counter-2")
        
        print(f"Initial active threads: {threading.active_count()}")
        print("-"*70)
        
        # Start threads
        print("\nStarting threads...")
        thread_1.start()
        thread_2.start()
        
        print(f"Active threads after starting: {threading.active_count()}")
        print(f"Current thread: {threading.current_thread().name}")
        print("-"*70)
        
        # Wait for threads to complete
        print("\nWaiting for threads to complete...")
        thread_1.join()
        thread_2.join()
        
        # Display final state
        print(f"\nActive threads after joining: {threading.active_count()}")
        print(f"Final shared list ({len(self.shared_list)} elements): {self.shared_list}")
        print("\n Threading demonstration complete!\n")
    
    def demonstrate_race_condition(self) -> None:
        """
        Demonstrate race conditions when multiple threads access shared data.
        """
        print("\n" + "="*70)
        print("RACE CONDITION DEMONSTRATION")
        print("="*70)
        
        # Use a local variable to avoid polluting instance state
        counter = 0
        
        def unsafe_increment():
            """Increment counter without synchronization."""
            nonlocal counter
            for _ in range(100):
                # Simulate race condition
                temp = counter
                time.sleep(0.0001)  # Increase chance of context switch
                counter = temp + 1
        
        print("Creating two threads incrementing a shared counter WITHOUT synchronization...")
        print("Each thread will increment 100 times (expected total: 200)")
        
        thread_a = threading.Thread(target=unsafe_increment)
        thread_b = threading.Thread(target=unsafe_increment)
        
        thread_a.start()
        thread_b.start()
        
        thread_a.join()
        thread_b.join()
        
        print(f"Expected value: 200")
        print(f"Actual value: {counter}")
        print(" Results are inconsistent due to race conditions!")
        print(" The actual value may vary each time you run this demonstration.\n")
    
    def demonstrate_thread_safety(self) -> None:
        """
        Demonstrate thread safety using locks.
        """
        print("\n" + "="*70)
        print("THREAD SAFETY WITH LOCKS")
        print("="*70)
        
        counter = 0
        lock = threading.Lock()
        
        def safe_increment():
            """Increment counter with proper synchronization."""
            nonlocal counter
            for _ in range(100):
                with lock:  # Acquire lock for this block
                    temp = counter
                    time.sleep(0.0001)
                    counter = temp + 1
        
        print("Creating two threads incrementing a shared counter WITH synchronization...")
        print("Each thread will increment 100 times (expected total: 200)")
        
        thread_a = threading.Thread(target=safe_increment)
        thread_b = threading.Thread(target=safe_increment)
        
        thread_a.start()
        thread_b.start()
        
        thread_a.join()
        thread_b.join()
        
        print(f"Expected value: 200")
        print(f"Actual value: {counter}")
        print(" Values are consistent with proper synchronization!\n")
    
    def demonstrate_thread_pool(self) -> None:
        """
        Demonstrate using multiple threads for parallel processing.
        """
        print("\n" + "="*70)
        print("THREAD POOL DEMONSTRATION")
        print("="*70)
        
        results = []
        
        def process_item(item: int) -> str:
            """Simulate processing an item with a delay."""
            time.sleep(0.05)  # Simulate work
            result = f"Processed item {item}"
            results.append(result)
            return result
        
        items = list(range(10))
        threads = []
        
        print(f"Processing {len(items)} items in parallel...")
        
        # Create and start threads
        for item in items:
            thread = threading.Thread(target=process_item, args=(item,))
            threads.append(thread)
            thread.start()
        
        # Wait for all threads to complete
        for thread in threads:
            thread.join()
        
        # Sort results for consistent display
        results_sorted = sorted(results, key=lambda x: int(x.split()[-1]))
        print(f"Results ({len(results_sorted)} items):")
        for result in results_sorted:
            print(f"  {result}")
        print(" Thread pool completed!\n")
    
    def demonstrate_daemon_threads(self) -> None:
        """
        Demonstrate daemon threads that run in the background.
        """
        print("\n" + "="*70)
        print("DAEMON THREAD DEMONSTRATION")
        print("="*70)
        
        stop_event = threading.Event()
        
        def background_task():
            """A background task that runs until stopped."""
            iteration = 0
            while not stop_event.is_set():
                iteration += 1
                print(f"Background thread: iteration {iteration}")
                time.sleep(0.1)
            print("Background thread: stopped gracefully")
        
        print("Creating daemon thread that runs in the background...")
        daemon_thread = threading.Thread(target=background_task, daemon=True)
        daemon_thread.start()
        
        print("Daemon thread is running in the background.")
        print("Main thread will continue for 2 seconds, then exit.")
        print("The daemon thread will be automatically terminated when main exits.")
        print("\nPress Ctrl+C to stop early (or wait 2 seconds)...\n")
        
        # Let it run for 2 seconds
        time.sleep(2)
        
        # Signal the thread to stop
        stop_event.set()
        daemon_thread.join(timeout=1)
        
        print("\n Daemon thread terminated when main thread exited!")
        print(" Daemon threads are useful for background tasks that don't need cleanup.\n")
    
    def demonstrate_thread_communication(self) -> None:
        """
        Demonstrate communication between threads using events and queues.
        """
        print("\n" + "="*70)
        print("THREAD COMMUNICATION")
        print("="*70)
        
        import queue
        
        # Create a thread-safe queue
        task_queue = queue.Queue()
        result_queue = queue.Queue()
        
        def worker():
            """Worker thread that processes tasks from the queue."""
            while True:
                try:
                    task = task_queue.get(timeout=0.5)
                    if task is None:  # Poison pill
                        break
                    # Process the task
                    result = task * 2
                    time.sleep(0.1)  # Simulate work
                    result_queue.put((task, result))
                    task_queue.task_done()
                except queue.Empty:
                    break
        
        # Create and start worker threads
        print("Creating 3 worker threads...")
        workers = []
        for i in range(3):
            t = threading.Thread(target=worker, daemon=True)
            t.start()
            workers.append(t)
        
        # Add tasks to the queue
        tasks = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
        print(f"Adding {len(tasks)} tasks to the queue...")
        for task in tasks:
            task_queue.put(task)
        
        # Signal workers to stop
        for _ in workers:
            task_queue.put(None)
        
        # Wait for all tasks to be processed
        task_queue.join()
        
        # Collect and display results
        results = []
        while not result_queue.empty():
            try:
                task, result = result_queue.get_nowait()
                results.append((task, result))
            except queue.Empty:
                break
        
        results.sort()  # Sort by original task
        print("Task results:")
        for task, result in results:
            print(f"  {task} -> {result}")
        print(" Thread communication completed!\n")
    
    def run_all_demonstrations(self):
        """
        Run all threading demonstrations in sequence.
        """
        self.demonstrate_basic_threading()
        self.demonstrate_race_condition()
        self.demonstrate_thread_safety()
        self.demonstrate_thread_pool()
        self.demonstrate_daemon_threads()
        self.demonstrate_thread_communication()
        
        # Final summary
        self.print_summary()
    
    def print_summary(self):
        """
        Print a comprehensive summary of threading concepts.
        """
        print("\n" + "="*70)
        print("THREADING SUMMARY AND BEST PRACTICES")
        print("="*70)
        
        summary = """
        Threading Concepts:
        ┌──────────────────────────────────────────────────────────────┐
        │ 1. Thread Creation: threading.Thread(target=func, args=())   │
        │ 2. Thread Start: thread.start()                              │
        │ 3. Thread Join: thread.join() (wait for completion)          │
        │ 4. Daemon Threads: set daemon=True for background tasks      │
        │ 5. Synchronization: threading.Lock for shared resources      │
        │ 6. Communication: queue.Queue for thread-safe messaging      │
        │ 7. Signaling: threading.Event for thread coordination        │
        │ 8. Resource Limits: threading.Semaphore for throttling       │
        └──────────────────────────────────────────────────────────────┘
        
        Common Pitfalls to Avoid:
            Race Conditions: Unsynchronized access to shared data
            Deadlocks: Circular waiting for locks
            Thread Starvation: A thread never gets CPU time
            Memory Leaks: Threads not properly terminated
            GIL Limitations: CPU-bound tasks don't benefit much
        
        Best Practices:
            Use locks when modifying shared resources
            Use join() to ensure thread completion
            Use daemon threads for background services
            Use queues for thread-safe data exchange
            Handle exceptions properly in threads
            Use thread pools for managing multiple threads
            Consider multiprocessing for CPU-intensive tasks
        """
        print(summary)
        
        print("="*70)


def main():
    """
    Main entry point for the threading demonstration.
    """
    try:
        # Create and run the demonstration
        demo = ThreadingDemonstration()
        demo.run_all_demonstrations()
        
    except KeyboardInterrupt:
        print("\n\Demonstration interrupted by user!")
        print("Exiting gracefully...")
    except Exception as e:
        print(f"\An error occurred: {e}")
        print("Please check your code and try again.")


if __name__ == "__main__":
    main()