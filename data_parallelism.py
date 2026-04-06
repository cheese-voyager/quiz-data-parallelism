import multiprocessing
import time
import os

# ---------------------------------------------------------
# THE SINGLE TASK: To be applied to different data
# ---------------------------------------------------------
def process_data_chunk(data_chunk):
    """
    Simulates a heavy computation task applied to a specific subset of data.
    Operation: Squares every number in the provided chunk.
    """
    process_id = os.getpid()
    
    # This print statement proves that different data is being handled by different processes
    print(f"[Process {process_id}] Executing identical task on DIFFERENT DATA: {data_chunk[:3]}... to {data_chunk[-1]}")
    
    # Simulate processing time
    time.sleep(1.5) 
    
    # Perform the mathematical operation
    result = [x * x for x in data_chunk]
    return result

if __name__ == '__main__':
    print("=== Initiating Data Parallelism ===")
    
    # 1. Generate the main dataset (e.g., numbers 1 to 40)
    full_dataset = list(range(1, 41))
    
    # 2. Partition the data: Split the full dataset into 4 separate chunks
    # This step is crucial to show that we are dividing the DATA, not the task
    chunk_size = 10
    data_chunks = [full_dataset[i:i + chunk_size] for i in range(0, len(full_dataset), chunk_size)]
    
    print(f"Original dataset partitioned into {len(data_chunks)} chunks.\n")

    # 3. Create a pool of worker processes
    # We assign 4 parallel processes to handle our 4 data chunks simultaneously
    with multiprocessing.Pool(processes=4) as pool:
        
        # 4. EXECUTE DATA PARALLELISM
        # pool.map() applies the SAME 'process_data_chunk' function to the DIFFERENT 'data_chunks'
        results = pool.map(process_data_chunk, data_chunks)

    print("\n=== All Parallel Processes Completed ===")
    
    # Recombine the processed chunks back into a single dataset
    flattened_results = [item for sublist in results for item in sublist]
    print(f"Total processed items: {len(flattened_results)}")
    print(f"Sample of final computed data: {flattened_results[:5]} ... {flattened_results[-5:]}")