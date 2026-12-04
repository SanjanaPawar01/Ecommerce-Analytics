{
 "cells": [
  {
   "cell_type": "markdown",
   "id": "d41ae43b-131f-47b3-8397-74eca2341c7d",
   "metadata": {},
   "source": [
    "# Import libraries"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 67,
   "id": "b93ed4d7-7a0c-4cce-a3ff-240e98d209c3",
   "metadata": {},
   "outputs": [],
   "source": [
    "import pandas as pd\n",
    "import numpy as np\n",
    "import matplotlib.pyplot as plt\n",
    "import seaborn as sns\n",
    "import os"
   ]
  },
  {
   "cell_type": "markdown",
   "id": "7b329bab-897e-4a58-b298-6b69d222b162",
   "metadata": {},
   "source": [
    "# Load the dataset"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 68,
   "id": "74266cee-8237-466f-99a7-14ef8501f0af",
   "metadata": {},
   "outputs": [
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "  InvoiceNo StockCode                          Description  Quantity  \\\n",
      "0    536365    85123A   WHITE HANGING HEART T-LIGHT HOLDER         6   \n",
      "1    536365     71053                  WHITE METAL LANTERN         6   \n",
      "2    536365    84406B       CREAM CUPID HEARTS COAT HANGER         8   \n",
      "3    536365    84029G  KNITTED UNION FLAG HOT WATER BOTTLE         6   \n",
      "4    536365    84029E       RED WOOLLY HOTTIE WHITE HEART.         6   \n",
      "\n",
      "        InvoiceDate  UnitPrice  CustomerID         Country  \n",
      "0  01-12-2010 08:26       2.55     17850.0  United Kingdom  \n",
      "1  01-12-2010 08:26       3.39     17850.0  United Kingdom  \n",
      "2  01-12-2010 08:26       2.75     17850.0  United Kingdom  \n",
      "3  01-12-2010 08:26       3.39     17850.0  United Kingdom  \n",
      "4  01-12-2010 08:26       3.39     17850.0  United Kingdom  \n"
     ]
    }
   ],
   "source": [
    "df = pd.read_csv(\"Online_Retail.csv\", encoding=\"ISO-8859-1\")\n",
    "print(df.head())"
   ]
  },
  {
   "cell_type": "markdown",
   "id": "c4a869c7-be53-4dae-b9ef-e6015d445ef8",
   "metadata": {},
   "source": [
    "# Understand the data"
   ]
  },
  {
   "cell_type": "markdown",
   "id": "20ea1871-06f7-4b03-ab55-f8c46e0c889a",
   "metadata": {},
   "source": [
    "# Number of rows and columns"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 70,
   "id": "ff0c2200-f4c4-47f8-8c25-5a2f3af43da5",
   "metadata": {},
   "outputs": [
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "(541909, 8)\n"
     ]
    }
   ],
   "source": [
    "print(df.shape)"
   ]
  },
  {
   "cell_type": "markdown",
   "id": "040770fe-a02e-4b2c-9888-2c693fa11397",
   "metadata": {},
   "source": [
    "# Column names"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 71,
   "id": "a8f1b1a2-b98e-4cc5-bd21-eb855a8ae0ff",
   "metadata": {},
   "outputs": [
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "Index(['InvoiceNo', 'StockCode', 'Description', 'Quantity', 'InvoiceDate',\n",
      "       'UnitPrice', 'CustomerID', 'Country'],\n",
      "      dtype='str')\n"
     ]
    }
   ],
   "source": [
    "print(df.columns)"
   ]
  },
  {
   "cell_type": "markdown",
   "id": "fb6c43ae-946a-442d-b6f5-2e1b91327cd2",
   "metadata": {},
   "source": [
    "# Data types"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 72,
   "id": "1bc9c491-7f71-4494-b1aa-fbfdc28819f9",
   "metadata": {},
   "outputs": [
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "<class 'pandas.DataFrame'>\n",
      "RangeIndex: 541909 entries, 0 to 541908\n",
      "Data columns (total 8 columns):\n",
      " #   Column       Non-Null Count   Dtype  \n",
      "---  ------       --------------   -----  \n",
      " 0   InvoiceNo    541909 non-null  str    \n",
      " 1   StockCode    541909 non-null  str    \n",
      " 2   Description  540455 non-null  str    \n",
      " 3   Quantity     541909 non-null  int64  \n",
      " 4   InvoiceDate  541909 non-null  str    \n",
      " 5   UnitPrice    541909 non-null  float64\n",
      " 6   CustomerID   406829 non-null  float64\n",
      " 7   Country      541909 non-null  str    \n",
      "dtypes: float64(2), int64(1), str(5)\n",
      "memory usage: 67.8 MB\n",
      "None\n"
     ]
    }
   ],
   "source": [
    "print(df.info())"
   ]
  },
  {
   "cell_type": "markdown",
   "id": "3b4d6a94-ec17-4ff1-9cbc-fcb7230d19d1",
   "metadata": {},
   "source": [
    "# Statistical summary"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 73,
   "id": "36b81ad2-2f37-4b3f-a762-b6e0b8d73c4c",
   "metadata": {},
   "outputs": [
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "            Quantity      UnitPrice     CustomerID\n",
      "count  541909.000000  541909.000000  406829.000000\n",
      "mean        9.552250       4.611114   15287.690570\n",
      "std       218.081158      96.759853    1713.600303\n",
      "min    -80995.000000  -11062.060000   12346.000000\n",
      "25%         1.000000       1.250000   13953.000000\n",
      "50%         3.000000       2.080000   15152.000000\n",
      "75%        10.000000       4.130000   16791.000000\n",
      "max     80995.000000   38970.000000   18287.000000\n"
     ]
    }
   ],
   "source": [
    "print(df.describe())"
   ]
  },
  {
   "cell_type": "markdown",
   "id": "a8059a6d-1015-4dd1-ae88-6e0eaeb06b76",
   "metadata": {},
   "source": [
    "# Missing values"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 74,
   "id": "2c168640-59ff-4d0e-93cb-d941735581d2",
   "metadata": {},
   "outputs": [
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "InvoiceNo           0\n",
      "StockCode           0\n",
      "Description      1454\n",
      "Quantity            0\n",
      "InvoiceDate         0\n",
      "UnitPrice           0\n",
      "CustomerID     135080\n",
      "Country             0\n",
      "dtype: int64\n"
     ]
    }
   ],
   "source": [
    "print(df.isnull().sum())"
   ]
  },
  {
   "cell_type": "markdown",
   "id": "b1e552e4-5d2c-4027-97cb-e8639d0447ce",
   "metadata": {},
   "source": [
    "# Duplicate records"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 75,
   "id": "35b1252b-484b-4817-bf62-ee17758d7524",
   "metadata": {},
   "outputs": [
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "5268\n"
     ]
    }
   ],
   "source": [
    "print(df.duplicated().sum())"
   ]
  },
  {
   "cell_type": "markdown",
   "id": "8810afee-ccae-4db5-9a23-681e06e3dda8",
   "metadata": {},
   "source": [
    "# Unique customers"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 76,
   "id": "fe1404a9-8de1-485d-ada3-d4cdf764ff66",
   "metadata": {},
   "outputs": [
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "4372\n"
     ]
    }
   ],
   "source": [
    "print(df['CustomerID'].nunique())"
   ]
  },
  {
   "cell_type": "markdown",
   "id": "8b933c62-ee58-4835-a7ec-d95a8325b821",
   "metadata": {},
   "source": [
    "# Unique products"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 77,
   "id": "d6a11b20-fb45-46b2-a7a7-e6cc3643a1c8",
   "metadata": {},
   "outputs": [
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "4070\n"
     ]
    }
   ],
   "source": [
    "print(df['StockCode'].nunique())"
   ]
  },
  {
   "cell_type": "markdown",
   "id": "528ebed6-b80f-4f3d-af80-71ec2d576a51",
   "metadata": {},
   "source": [
    "# Unique invoices"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 78,
   "id": "00bcfdb0-6dc6-4ac2-8a01-0b404deb3ab2",
   "metadata": {},
   "outputs": [
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "25900\n"
     ]
    }
   ],
   "source": [
    "print(df['InvoiceNo'].nunique())"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": null,
   "id": "f2c39e6e-0d24-4bf8-9eba-328a012acdcf",
   "metadata": {},
   "outputs": [],
   "source": []
  },
  {
   "cell_type": "code",
   "execution_count": 79,
   "id": "d2017f9d-bc8f-492e-a690-fae405db5db0",
   "metadata": {},
   "outputs": [
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "(541909, 8)\n",
      "Index(['InvoiceNo', 'StockCode', 'Description', 'Quantity', 'InvoiceDate',\n",
      "       'UnitPrice', 'CustomerID', 'Country'],\n",
      "      dtype='str')\n",
      "<class 'pandas.DataFrame'>\n",
      "RangeIndex: 541909 entries, 0 to 541908\n",
      "Data columns (total 8 columns):\n",
      " #   Column       Non-Null Count   Dtype  \n",
      "---  ------       --------------   -----  \n",
      " 0   InvoiceNo    541909 non-null  str    \n",
      " 1   StockCode    541909 non-null  str    \n",
      " 2   Description  540455 non-null  str    \n",
      " 3   Quantity     541909 non-null  int64  \n",
      " 4   InvoiceDate  541909 non-null  str    \n",
      " 5   UnitPrice    541909 non-null  float64\n",
      " 6   CustomerID   406829 non-null  float64\n",
      " 7   Country      541909 non-null  str    \n",
      "dtypes: float64(2), int64(1), str(5)\n",
      "memory usage: 67.8 MB\n",
      "None\n",
      "            Quantity      UnitPrice     CustomerID\n",
      "count  541909.000000  541909.000000  406829.000000\n",
      "mean        9.552250       4.611114   15287.690570\n",
      "std       218.081158      96.759853    1713.600303\n",
      "min    -80995.000000  -11062.060000   12346.000000\n",
      "25%         1.000000       1.250000   13953.000000\n",
      "50%         3.000000       2.080000   15152.000000\n",
      "75%        10.000000       4.130000   16791.000000\n",
      "max     80995.000000   38970.000000   18287.000000\n",
      "InvoiceNo           0\n",
      "StockCode           0\n",
      "Description      1454\n",
      "Quantity            0\n",
      "InvoiceDate         0\n",
      "UnitPrice           0\n",
      "CustomerID     135080\n",
      "Country             0\n",
      "dtype: int64\n",
      "5268\n",
      "4372\n",
      "4070\n",
      "25900\n"
     ]
    }
   ],
   "source": [
    "# Number of rows and columns\n",
    "print(df.shape)\n",
    "\n",
    "# Column names\n",
    "print(df.columns)\n",
    "\n",
    "# Data types\n",
    "print(df.info())\n",
    "\n",
    "# Statistical summary\n",
    "print(df.describe())\n",
    "\n",
    "# Missing values\n",
    "print(df.isnull().sum())\n",
    "\n",
    "# Duplicate records\n",
    "print(df.duplicated().sum())\n",
    "\n",
    "# Unique customers\n",
    "print(df['CustomerID'].nunique())\n",
    "\n",
    "# Unique products\n",
    "print(df['StockCode'].nunique())\n",
    "\n",
    "# Unique invoices\n",
    "print(df['InvoiceNo'].nunique())"
   ]
  },
  {
   "cell_type": "markdown",
   "id": "65264549-f472-4110-8f9b-c923178645db",
   "metadata": {},
   "source": [
    "# Handle missing values"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 80,
   "id": "bc5ac7e6-ab8f-4dc6-92c1-4042818ef008",
   "metadata": {},
   "outputs": [
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "InvoiceNo           0\n",
      "StockCode           0\n",
      "Description      1454\n",
      "Quantity            0\n",
      "InvoiceDate         0\n",
      "UnitPrice           0\n",
      "CustomerID     135080\n",
      "Country             0\n",
      "dtype: int64\n"
     ]
    }
   ],
   "source": [
    "print(df.isnull().sum())"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 81,
   "id": "a8f3dba2-425a-4cdb-a32e-fb4387ea7ea4",
   "metadata": {},
   "outputs": [],
   "source": [
    "df = df.dropna(subset=['CustomerID'])"
   ]
  },
  {
   "cell_type": "markdown",
   "id": "a3435b56-1fea-4aeb-bc27-92aeb450c041",
   "metadata": {},
   "source": [
    "# Remove duplicates"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 82,
   "id": "30eee769-5a15-4dc9-9018-62380e520b3c",
   "metadata": {},
   "outputs": [],
   "source": [
    "df = df.drop_duplicates()"
   ]
  },
  {
   "cell_type": "markdown",
   "id": "97a6e5d0-9465-475f-9cff-177f85292fbb",
   "metadata": {},
   "source": [
    "# Convert data types"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 83,
   "id": "0b019846-ea5d-4ed0-85ba-8f73341af6fd",
   "metadata": {},
   "outputs": [],
   "source": [
    "# Convert data types\n",
    "\n",
    "df['CustomerID'] = (\n",
    "    df['CustomerID'].astype('Int64').astype(str)\n",
    ")\n",
    "\n",
    "df['InvoiceDate'] = pd.to_datetime(\n",
    "    df['InvoiceDate'],\n",
    "    dayfirst=True\n",
    ")"
   ]
  },
  {
   "cell_type": "markdown",
   "id": "a9225c07-5f11-4a23-b6f6-8bfb2d1baea0",
   "metadata": {},
   "source": [
    "# Identify cancelled transactions"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 84,
   "id": "b3e78fdd-cd9d-4b77-bff1-07c339d3cf58",
   "metadata": {},
   "outputs": [
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "(8872, 8)\n"
     ]
    }
   ],
   "source": [
    "df['InvoiceNo'] = df['InvoiceNo'].astype(str)\n",
    "\n",
    "cancelled = df[\n",
    "    df['InvoiceNo'].str.startswith('C')\n",
    "]\n",
    "\n",
    "print(cancelled.shape)"
   ]
  },
  {
   "cell_type": "markdown",
   "id": "d7ce3a10-78b5-4540-8275-7e94a60b0c99",
   "metadata": {},
   "source": [
    "# Separate sales and cancelled transactions"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 85,
   "id": "c4aaead2-daa5-4ddc-a141-7ec7d2f38008",
   "metadata": {},
   "outputs": [],
   "source": [
    "sales = df[\n",
    "    (~df['InvoiceNo'].str.startswith('C')) &\n",
    "    (df['Quantity'] > 0) &\n",
    "    (df['UnitPrice'] > 0)\n",
    "].copy()"
   ]
  },
  {
   "cell_type": "markdown",
   "id": "ce07022d-2b13-4501-be30-ee39d6efe52c",
   "metadata": {},
   "source": [
    "# Create a revenue column"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 86,
   "id": "c94d1e5a-a0ca-4747-b72a-8d6871911b7e",
   "metadata": {},
   "outputs": [],
   "source": [
    "sales['Revenue'] = (\n",
    "    sales['Quantity'] * sales['UnitPrice']\n",
    ")"
   ]
  },
  {
   "cell_type": "markdown",
   "id": "af059afb-de90-42fe-9ed1-2c96b6533575",
   "metadata": {},
   "source": [
    "# Create date-related columns"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 87,
   "id": "f5722ff7-608f-4101-a84c-49e5a47b4736",
   "metadata": {},
   "outputs": [],
   "source": [
    "sales['Year'] = sales['InvoiceDate'].dt.year\n",
    "\n",
    "sales['Month'] = sales['InvoiceDate'].dt.month\n",
    "\n",
    "sales['MonthName'] = (\n",
    "    sales['InvoiceDate'].dt.strftime('%B')\n",
    ")\n",
    "\n",
    "sales['Quarter'] = (\n",
    "    sales['InvoiceDate'].dt.quarter\n",
    ")\n",
    "\n",
    "sales['YearMonth'] = (\n",
    "    sales['InvoiceDate'].dt.to_period('M').astype(str)\n",
    ")"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 88,
   "id": "19dc0475-9905-4b28-b363-334d6554e687",
   "metadata": {},
   "outputs": [],
   "source": [
    "os.makedirs(\"Dataset\", exist_ok=True)"
   ]
  },
  {
   "cell_type": "markdown",
   "id": "db6c1f73-3c87-495b-a356-da5fcb5681f8",
   "metadata": {},
   "source": [
    "# Save cleaned data"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 89,
   "id": "6edd95bb-61e1-4155-8e66-a4ee238bdd00",
   "metadata": {},
   "outputs": [],
   "source": [
    "sales.to_csv(\n",
    "    \"Dataset/cleaned_sales.csv\",\n",
    "    index=False\n",
    ")\n",
    "\n",
    "df.to_csv(\n",
    "    \"Dataset/cleaned_transactions.csv\",\n",
    "    index=False\n",
    ")"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 90,
   "id": "31bb4c5c-20f9-43f9-a040-8bd5a396a7ed",
   "metadata": {},
   "outputs": [
    {
     "data": {
      "text/plain": [
       "['cleaned_sales.csv', 'cleaned_transactions.csv']"
      ]
     },
     "execution_count": 90,
     "metadata": {},
     "output_type": "execute_result"
    }
   ],
   "source": [
    "os.listdir(\"Dataset\")"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": null,
   "id": "798f04a2-fbcb-49fe-ae16-dffe8dc0e208",
   "metadata": {},
   "outputs": [],
   "source": []
  }
 ],
 "metadata": {
  "kernelspec": {
   "display_name": "Python 3 (ipykernel)",
   "language": "python",
   "name": "python3"
  },
  "language_info": {
   "codemirror_mode": {
    "name": "ipython",
    "version": 3
   },
   "file_extension": ".py",
   "mimetype": "text/x-python",
   "name": "python",
   "nbconvert_exporter": "python",
   "pygments_lexer": "ipython3",
   "version": "3.14.6"
  }
 },
 "nbformat": 4,
 "nbformat_minor": 5
}
