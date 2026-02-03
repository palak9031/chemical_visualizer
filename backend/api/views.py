from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.parsers import MultiPartParser, FormParser
import pandas as pd

class FileUploadView(APIView):
    parser_classes = (MultiPartParser, FormParser)

    def post(self, request, *args, **kwargs):
        print("------------------------------------------------")
        print("📥 FILE RECEIVED! Starting processing...")

        file_obj = request.FILES['file']
        
        try:
            # 1. Read the CSV
            df = pd.read_csv(file_obj)
            print("✅ CSV Read Successfully.")
            print("👀 Columns found:", df.columns.tolist())

            # 2. Clean Column Names (remove spaces, make lowercase to match)
            # This helps if your CSV has " Flowrate " instead of "Flowrate"
            df.columns = df.columns.str.strip()

            # 3. Calculate Averages (Check if columns exist first)
            averages = {}
            
            # Check Flowrate
            if 'Flowrate' in df.columns:
                averages['Flowrate'] = df['Flowrate'].mean()
            else:
                print("⚠️ WARNING: 'Flowrate' column missing in CSV")
                averages['Flowrate'] = 0

            # Check Pressure
            if 'Pressure' in df.columns:
                averages['Pressure'] = df['Pressure'].mean()
            else:
                print("⚠️ WARNING: 'Pressure' column missing in CSV")
                averages['Pressure'] = 0

            # Check Temperature
            if 'Temperature' in df.columns:
                averages['Temperature'] = df['Temperature'].mean()
            else:
                print("⚠️ WARNING: 'Temperature' column missing in CSV")
                averages['Temperature'] = 0

            print("📊 Calculated Averages:", averages)
            print("------------------------------------------------")

            # 4. Send Back to Frontend
            return Response({'averages': averages}, status=200)

        except Exception as e:
            print("❌ ERROR:", str(e))
            return Response({'error': str(e)}, status=500)